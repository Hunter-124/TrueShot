"""Black box: what the gun was doing when the power went, on the SD card within ~10 ms.

Range 2026-11-29: the Pi lost power at every live shot. Each cut took its own evidence with it. The press was
still in RAM (a session is written after the button is let go), the log's last seconds were in the page cache
(ext4 writes back every 5 s), and even the fire record, fsync'd from a thread the moment the command went out,
never reached the card. The Pi has no clock either: after a cut its date jumps back, so file names collide.

This file is written so that a cut loses at most the last ~10 ms:

- one file per pipeline start, named by the kernel's boot id (unique per boot, unlike the date) and a counter;
- PREALLOCATED (filled with zeros and fsync'd at start), so a write is an overwrite of blocks that already
  exist: `fdatasync` then has no metadata to journal and takes 1.6 ms (p95 3.4) on the Pi 3B's card, against
  20-100 ms for an append;
- written by a PROCESS of its own, fed through a pipe: the frame loop only pickles a small record (a writer
  thread in the pipeline's process cost the Pi 3B ~2 ms a frame in detection alone, interpreter lock);
  the writer flushes whatever arrived every FLUSH_S (10 ms) and at once after an event;
- records are JSON lines; the reader stops at the first NUL byte (the unwritten tail) or a torn line.

What goes in: a start record (boot id, uptime, wall clock as the Pi believes it, servo pulses), a heartbeat
every 2 s (Pi temperature and supply / throttle flags), the Pi's under-voltage alarm whenever it changes
(rpi_volt in0_lcrit_alarm, read every 50 ms), the arming button, every event (fire / recoil / no_recoil),
every servo PWM command, and while the button is held or a shot is awaited: one line per frame and every IMU
sample (500 Hz). How a file ends says how the run ended:
  stop   the pipeline closed cleanly
  eof    the pipeline process died (a crash, a kill) but the Pi stayed up: the writer saw its pipe close
  none   the power went (or the whole Pi hung)
`trueshot blackbox` reads them back (tools/blackbox.py).

Nothing here can stop the gun: every error is logged once and the box goes quiet.
"""

from __future__ import annotations

import glob
import json
import logging
import multiprocessing as mp
import os
import threading
import time
from pathlib import Path

log = logging.getLogger("trueshot.blackbox")

SIZE_BYTES = 32 * 1024 * 1024   # ~800 s of armed data (IMU at 500 Hz is most of it): a whole range day
FLUSH_S = 0.010
UV_POLL_S = 0.050
KEEP_FILES = 40
UV_GLOB = "/sys/class/hwmon/hwmon*/in0_lcrit_alarm"
SUFFIX = ".bb"
_URGENT = "!"   # a record kind prefixed with this is flushed at once


def boot_id() -> str:
    try:
        return Path("/proc/sys/kernel/random/boot_id").read_text().strip().replace("-", "")[:12]
    except OSError:
        return "noboot" + format(int(time.time()), "x")


def uptime_s() -> float | None:
    try:
        return float(Path("/proc/uptime").read_text().split()[0])
    except (OSError, ValueError, IndexError):
        return None


class BlackBox:
    """The pipeline's side: queue records into the pipe. The file is the writer process's business."""

    def __init__(self, directory: str | os.PathLike, size_bytes: int = SIZE_BYTES, keep: int = KEEP_FILES,
                 uv_path: str | None = None, flush_s: float = FLUSH_S, clock=time.monotonic_ns):
        self.dir = Path(directory)
        self.size = int(size_bytes)
        self.keep = int(keep)
        self.flush_s = float(flush_s)
        self._clock = clock
        if uv_path is None:
            hits = sorted(glob.glob(UV_GLOB))
            uv_path = hits[0] if hits else None
        self.uv_path = uv_path
        self._conn = None
        self._proc = None
        self._send_lock = threading.Lock()  # frame loop, health thread and servo timers all send
        self._dead = False
        self.path: Path | None = None

    # ------------------------------------------------------------------ producer side (any thread)
    def record(self, rec: dict) -> None:
        if self._dead or self._conn is None:
            return
        rec.setdefault("m", int(self._clock()))
        try:
            with self._send_lock:
                self._conn.send(rec)
        except (OSError, ValueError, TypeError) as exc:  # the writer is gone, or an unpicklable value
            self._give_up(f"send failed: {exc}")

    def event(self, ev: dict) -> None:
        self.record({"k": _URGENT + "ev", **ev})  # a fire / recoil goes to the card now, not at the next tick

    def imu(self, samples) -> None:
        if not samples:
            return
        self.record({"k": "imu", "s": [(int(s.t_ns), float(s.accel[0]), float(s.accel[1]), float(s.accel[2]),
                                        float(s.gyro[0]), float(s.gyro[1]), float(s.gyro[2])) for s in samples]})

    # ------------------------------------------------------------------ lifecycle
    def start(self, info: dict | None = None) -> None:
        if self._proc is not None or self._dead:
            return
        try:
            self.dir.mkdir(parents=True, exist_ok=True)
            bid = boot_id()
            n = len(list(self.dir.glob(f"{bid}-*{SUFFIX}")))
            self.path = self.dir / f"{bid}-{n:02d}{SUFFIX}"
            self.path.touch()  # the name is taken now; the writer preallocates it
            ctx = mp.get_context("spawn")  # nothing of the pipeline's threads or camera handles in the child
            recv, conn = ctx.Pipe(duplex=False)
            self._proc = ctx.Process(target=_writer_main, name="trueshot-blackbox", daemon=True,
                                     args=(recv, str(self.path), self.size, self.keep, self.uv_path, self.flush_s))
            self._proc.start()
            recv.close()
            # the start record goes first, before any other thread can see the pipe
            conn.send({"k": "start", "m": int(self._clock()), "boot": boot_id(), "up_s": uptime_s(),
                       "wall": time.strftime("%Y-%m-%d %H:%M:%S"), "pid": os.getpid(), "uv_path": self.uv_path,
                       **(info or {})})
            self._conn = conn
        except (OSError, ValueError, TypeError) as exc:
            self._give_up(f"cannot start: {exc}")

    def close(self, reason: str = "stop") -> None:
        if self._proc is None:
            return
        self.record({"k": "stop", "why": reason})
        try:
            with self._send_lock:
                self._conn.send(None)  # the writer flushes and exits
                self._conn.close()
        except OSError:
            pass
        self._proc.join(timeout=10.0)
        if self._proc.is_alive():
            self._proc.kill()
        self._proc = None
        self._conn = None

    def _give_up(self, why: str) -> None:
        if not self._dead:
            log.warning("black box off: %s", why)
        self._dead = True


# ---------------------------------------------------------------------------------------- writer process
def _writer_main(conn, path: str, size: int, keep: int, uv_path: str | None, flush_s: float) -> None:
    try:
        os.nice(5)  # below the frame loop, above nothing that matters
    except OSError:
        pass
    try:
        fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
        _preallocate(fd, size)
        _prune(Path(path).parent, keep, Path(path))
    except OSError as exc:
        print(f"black box: cannot preallocate {path}: {exc}", flush=True)
        return
    off = 0
    full = False
    uv_fd = None
    uv_last = None
    uv_next = 0.0
    pending: list[bytes] = []
    last_flush = time.monotonic()
    done = False
    while not done:
        urgent = False
        try:
            if conn.poll(flush_s):
                while True:  # drain everything that is waiting
                    rec = conn.recv()
                    if rec is None:
                        done = True
                        break
                    k = rec.get("k", "")
                    if k.startswith(_URGENT):
                        rec["k"] = k[1:]
                        urgent = True
                    pending.append(_encode(rec))
                    if not conn.poll(0):
                        break
        except (EOFError, OSError):
            # the pipeline died without closing the box (a crash or a kill), the Pi is still up
            pending.append(_encode({"k": "eof", "m": time.monotonic_ns()}))
            done = True
        now = time.monotonic()
        if uv_path and now >= uv_next:
            uv_next = now + UV_POLL_S
            try:
                if uv_fd is None:
                    uv_fd = os.open(uv_path, os.O_RDONLY)
                v = int(os.pread(uv_fd, 16, 0).strip() or 0)
                if v != uv_last:
                    uv_last = v
                    pending.append(_encode({"k": "uv", "alarm": v, "m": time.monotonic_ns()}))
                    urgent = True
            except (OSError, ValueError):
                pass
        if pending and not full and (urgent or done or now - last_flush >= flush_s):
            data = b"".join(x for x in pending if x)
            pending = []
            last_flush = now
            if off + len(data) > size:
                full = True
                print(f"black box {path} is full ({size >> 20} MB): nothing more is kept this run", flush=True)
                continue
            try:
                os.pwrite(fd, data, off)
                os.fdatasync(fd)
                off += len(data)
            except OSError as exc:
                print(f"black box: write failed: {exc}", flush=True)
                return
    os.close(fd)


def _encode(rec: dict) -> bytes | None:
    if rec.get("k") == "imu":
        rec["s"] = [[t, round(ax, 2), round(ay, 2), round(az, 2), round(gx, 3), round(gy, 3), round(gz, 3)]
                    for t, ax, ay, az, gx, gy, gz in rec.get("s") or []]
    try:
        return (json.dumps(rec, separators=(",", ":"), default=str) + "\n").encode()
    except (TypeError, ValueError):
        return None


def _preallocate(fd: int, size: int) -> None:
    chunk = b"\0" * (1 << 20)
    off = 0
    while off < size:
        n = min(size - off, len(chunk))
        os.pwrite(fd, chunk[:n], off)
        off += n
    os.fsync(fd)


def _prune(directory: Path, keep: int, current: Path) -> None:
    files = sorted(directory.glob(f"*{SUFFIX}"), key=lambda p: p.stat().st_mtime)
    for p in files[:-keep] if len(files) > keep else []:
        if p != current:
            try:
                p.unlink()
            except OSError:
                pass


def read(path: str | os.PathLike) -> list[dict]:
    """The records of one black box file, up to the unwritten (zero) tail or a torn last line."""
    with open(path, "rb") as f:
        data = f.read()
    end = data.find(b"\0")
    if end >= 0:
        data = data[:end]
    out = []
    for line in data.split(b"\n"):
        if not line:
            continue
        try:
            out.append(json.loads(line))
        except ValueError:
            break  # torn by the power cut
    return out
