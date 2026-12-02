"""Black box: what the gun was doing when the power went, on the SD card within ~10 ms.

Range 2026-11-29: the Pi lost power at every live shot. Each cut took its own evidence with it. The press was
still in RAM (a session is written after the button is let go), the log's last seconds were in the page cache
(ext4 writes back every 5 s), and even the fire record, fsync'd from a thread the moment the command went out,
never reached the card. The Pi has no clock either: after a cut its date jumps back, so file names collide.

This file is written so that a cut loses at most the last ~10 ms:

- one file per pipeline start, named by the kernel's boot id (unique per boot, unlike the date) and a counter;
- PREALLOCATED (filled with zeros and fsync'd at start, in the background), so a write is an overwrite of
  blocks that already exist: `fdatasync` then has no metadata to journal and takes 1.6 ms (p95 3.4) on the
  Pi 3B's card, against 20-100 ms for an append;
- a writer thread flushes whatever is queued every FLUSH_S (10 ms);
- records are JSON lines; the reader stops at the first NUL byte (the unwritten tail).

What goes in: a start record (boot id, uptime, wall clock as the Pi believes it, servo pulses), a heartbeat
every second (Pi temperature and supply / throttle flags), the Pi's under-voltage alarm whenever it changes
(rpi_volt in0_lcrit_alarm, read every 50 ms), the arming button, every event (fire / recoil / no_recoil),
every servo PWM command, and while the button is held or a shot is awaited: one line per frame and every IMU
sample (500 Hz). A clean stop writes a stop record, so a file without one ended in a power cut.
`trueshot blackbox` reads them back (tools/blackbox.py).

Nothing here can stop the gun: every error is logged once and the box goes quiet.
"""

from __future__ import annotations

import glob
import json
import logging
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
        self._uv: int | None = None
        self._uv_next = 0.0
        self._pending: list[bytes] = []
        self._lock = threading.Lock()
        self._wake = threading.Event()
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None
        self._fd: int | None = None
        self._off = 0
        self._full = False
        self._dead = False
        self.path: Path | None = None

    # ------------------------------------------------------------------ producer side (any thread)
    def record(self, rec: dict) -> None:
        if self._dead:
            return
        rec.setdefault("m", int(self._clock()))
        try:
            line = (json.dumps(rec, separators=(",", ":"), default=_plain) + "\n").encode()
        except (TypeError, ValueError) as exc:
            log.debug("black box: unencodable record %r: %s", rec.get("k"), exc)
            return
        with self._lock:
            self._pending.append(line)

    def event(self, ev: dict) -> None:
        self.record({"k": "ev", **ev})
        self._wake.set()  # a fire / recoil goes to the card now, not at the next tick

    def imu(self, samples) -> None:
        if not samples:
            return
        rows = []
        for s in samples:
            a, g = s.accel, s.gyro
            rows.append([int(s.t_ns), round(float(a[0]), 2), round(float(a[1]), 2), round(float(a[2]), 2),
                         round(float(g[0]), 3), round(float(g[1]), 3), round(float(g[2]), 3)])
        self.record({"k": "imu", "s": rows})

    # ------------------------------------------------------------------ lifecycle
    def start(self, info: dict | None = None) -> None:
        if self._thread is not None or self._dead:
            return
        try:
            self.dir.mkdir(parents=True, exist_ok=True)
            bid = boot_id()
            n = len(list(self.dir.glob(f"{bid}-*{SUFFIX}")))
            self.path = self.dir / f"{bid}-{n:02d}{SUFFIX}"
            self._fd = os.open(self.path, os.O_RDWR | os.O_CREAT, 0o644)
        except OSError as exc:
            self._give_up(f"cannot open: {exc}")
            return
        self.record({"k": "start", "boot": boot_id(), "up_s": uptime_s(), "wall": time.strftime("%Y-%m-%d %H:%M:%S"),
                     "uv_path": self.uv_path, **(info or {})})
        self._thread = threading.Thread(target=self._run, name="trueshot-blackbox", daemon=True)
        self._thread.start()

    def close(self, reason: str = "stop") -> None:
        if self._thread is None:
            return
        self.record({"k": "stop", "why": reason})
        self._stop.set()
        self._wake.set()
        self._thread.join(timeout=5.0)
        self._thread = None
        if self._fd is not None:
            try:
                os.close(self._fd)
            except OSError:
                pass
            self._fd = None

    # ------------------------------------------------------------------ writer thread
    def _run(self) -> None:
        try:
            self._preallocate()
            self._prune()
        except OSError as exc:
            self._give_up(f"cannot preallocate {self.path}: {exc}")
            return
        while True:
            stopping = self._stop.is_set()
            self._poll_uv()
            self._flush()
            if stopping or self._dead:
                return
            self._wake.wait(self.flush_s)
            self._wake.clear()

    def _preallocate(self) -> None:
        chunk = b"\0" * (1 << 20)
        left = self.size
        off = 0
        while left > 0:
            n = min(left, len(chunk))
            os.pwrite(self._fd, chunk[:n], off)
            off += n
            left -= n
        os.fsync(self._fd)

    def _prune(self) -> None:
        files = sorted(self.dir.glob(f"*{SUFFIX}"), key=lambda p: p.stat().st_mtime)
        for p in files[:-self.keep] if len(files) > self.keep else []:
            if p != self.path:
                try:
                    p.unlink()
                except OSError:
                    pass

    def _poll_uv(self) -> None:
        if self.uv_path is None:
            return
        now = time.monotonic()
        if now < self._uv_next:
            return
        self._uv_next = now + UV_POLL_S
        try:
            v = int(Path(self.uv_path).read_text().strip() or 0)
        except (OSError, ValueError):
            return
        if v != self._uv:
            self._uv = v
            self.record({"k": "uv", "alarm": v})

    def _flush(self) -> None:
        with self._lock:
            lines, self._pending = self._pending, []
        if not lines or self._full:
            return
        data = b"".join(lines)
        if self._off + len(data) > self.size:
            self._full = True
            log.warning("black box %s is full (%d MB): nothing more is kept this run", self.path, self.size >> 20)
            return
        try:
            os.pwrite(self._fd, data, self._off)
            os.fdatasync(self._fd)
            self._off += len(data)
        except OSError as exc:
            self._give_up(f"write failed: {exc}")

    def _give_up(self, why: str) -> None:
        if not self._dead:
            log.warning("black box off: %s", why)
        self._dead = True


def _plain(o):
    try:
        import numpy as np  # noqa: PLC0415

        if isinstance(o, np.generic):
            return o.item()
        if isinstance(o, np.ndarray):
            return o.tolist()
    except ImportError:
        pass
    return str(o)


def read(path: str | os.PathLike) -> list[dict]:
    """The records of one black box file, up to the unwritten (zero) tail or a torn last line."""
    out = []
    with open(path, "rb") as f:
        data = f.read()
    end = data.find(b"\0")
    if end >= 0:
        data = data[:end]
    for line in data.split(b"\n"):
        if not line:
            continue
        try:
            out.append(json.loads(line))
        except ValueError:
            break  # torn by the power cut
    return out
