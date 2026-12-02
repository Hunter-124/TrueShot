"""trueshot blackbox: how each pipeline run ended - a clean stop, or a power cut, and what the gun was doing then.

    trueshot blackbox                      # every file in logs/blackbox (newest last)
    trueshot blackbox logs/blackbox/*.bb   # these files
    trueshot blackbox --json ...

For a run that ended in a power cut (no stop record) it says how long after the last fire command the last
record reached the card, whether the IMU had felt the recoil by then (|a| above RECOIL_G) and when, what the servo
had been told, and whether the Pi's under-voltage alarm rose first. Records are at most ~10 ms late, so:

  died before the recoil, alarm up   -> the supply sagged under load (the servo move): an overcurrent / supply issue
  died before the recoil, no alarm   -> something opened (a connection, the pack's protection) before the shot
  died at or after the recoil        -> the shot did it: the shock (a connection, a trim pot, a cell) or the servo
                                        fighting the recoil; the IMU and alarm lines around it say which came first
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
from pathlib import Path

from trueshot.app.blackbox import SUFFIX, boot_id, read

RECOIL_G = 5.0
G = 9.80665


def default_dir() -> Path:
    lf = os.environ.get("TRUESHOT_LOG_FILE")
    if lf:
        return Path(lf).parent / "blackbox"
    return Path("logs/blackbox")


def analyse(records: list[dict]) -> dict:
    out: dict = {"records": len(records)}
    if not records:
        out["verdict"] = "empty (the run ended before the box was ready)"
        return out
    start = next((r for r in records if r.get("k") == "start"), {})
    out.update(boot=start.get("boot"), up_s=start.get("up_s"), wall=start.get("wall"))
    stop = next((r for r in records if r.get("k") == "stop"), None)
    last_m = max(int(r.get("m", 0)) for r in records)
    imu = []
    for r in records:
        if r.get("k") == "imu":
            imu.extend(r.get("s") or [])
    imu_last = max((row[0] for row in imu), default=None)
    t_end = max(last_m, imu_last or 0)
    out["ran_s"] = round((t_end - int(start.get("m", t_end))) / 1e9, 1)
    events = [r for r in records if r.get("k") == "ev"]
    fires = [e for e in events if e.get("type") == "fire"]
    out["fires"] = len(fires)
    out["recoils"] = sum(1 for e in events if e.get("type") == "recoil")
    out["no_recoils"] = sum(1 for e in events if e.get("type") == "no_recoil")
    arming = [e for e in events if e.get("type") == "arming"]
    out["held_at_end"] = bool(arming and arming[-1].get("armed"))
    uv = [r for r in records if r.get("k") == "uv"]
    hb = [r for r in records if r.get("k") == "hb"]
    out["throttled_last"] = hb[-1].get("thr") if hb else None
    if stop is not None:
        out["ended"] = "clean stop"
        out["verdict"] = f"clean stop ({stop.get('why')})"
        return out
    if any(r.get("k") == "eof" for r in records):
        out["ended"] = "CRASH"
        out["verdict"] = ("the PIPELINE died (a crash or a kill) but the Pi stayed up: not a power cut. "
                          "Its traceback is in the run log / journalctl -u trueshot-run")
        return out
    out["ended"] = "POWER CUT"
    if not fires:
        out["verdict"] = (f"POWER CUT with no fire command this run (last record {out['ran_s']} s after start; "
                          f"button {'HELD' if out['held_at_end'] else 'up'})")
        return out
    f = fires[-1]
    cmd = int(f.get("cmd_t_ns") or f.get("t_ns"))
    out["cut_after_cmd_ms"] = round((t_end - cmd) / 1e6, 1)
    after = [row for row in imu if row[0] >= cmd]
    out["imu_after_cmd_ms"] = round((after[-1][0] - cmd) / 1e6, 1) if after else None
    peak, t_peak, t_recoil = 0.0, None, None
    for row in after:
        g = math.sqrt(row[1] ** 2 + row[2] ** 2 + row[3] ** 2) / G
        if g > peak:
            peak, t_peak = g, (row[0] - cmd) / 1e6
        if t_recoil is None and g > RECOIL_G:
            t_recoil = (row[0] - cmd) / 1e6
    out["peak_g_after_cmd"] = round(peak, 2)
    out["peak_at_ms"] = None if t_peak is None else round(t_peak, 1)
    out["recoil_at_ms"] = None if t_recoil is None else round(t_recoil, 1)
    out["servo_after_cmd"] = [(round((int(r["m"]) - cmd) / 1e6, 1), r.get("op"), r.get("us"))
                              for r in records if r.get("k") == "pwm" and int(r["m"]) >= cmd - int(50e6)]
    uv_rise = [round((int(r["m"]) - cmd) / 1e6, 1) for r in uv if r.get("alarm") and int(r["m"]) >= cmd - int(2e9)]
    out["uv_alarm_ms"] = uv_rise
    out["expected_break_ms"] = f.get("fire_delay_ms")
    uv_txt = (f"under-voltage alarm rose at {uv_rise[0]:+.0f} ms" if uv_rise
              else "no under-voltage alarm (polled every 50 ms)")
    if t_recoil is not None:
        what = (f"POWER CUT {out['cut_after_cmd_ms']:.0f} ms after the fire command, AFTER the recoil "
                f"({t_recoil:.0f} ms, peak {peak:.1f} g): the shot did it")
    elif out["cut_after_cmd_ms"] < 500:
        what = (f"POWER CUT {out['cut_after_cmd_ms']:.0f} ms after the fire command, before any recoil reached the "
                f"card (IMU to {out['imu_after_cmd_ms']} ms, peak {peak:.1f} g; the shot was due at "
                f"~{f.get('fire_delay_ms')} ms)")
    else:
        what = (f"POWER CUT {out['cut_after_cmd_ms'] / 1000:.1f} s after the last fire command "
                f"(not at the shot; button {'HELD' if out['held_at_end'] else 'up'})")
    out["verdict"] = f"{what}; {uv_txt}"
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="trueshot blackbox", description=__doc__.split("\n")[0])
    ap.add_argument("files", nargs="*", help=f"black box files (default: every *{SUFFIX} in logs/blackbox)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    files = [Path(f) for f in args.files] or sorted(default_dir().glob(f"*{SUFFIX}"),
                                                    key=lambda p: p.stat().st_mtime)
    if not files:
        print(f"no black box files (looked in {default_dir()})", file=sys.stderr)
        return 1
    results = []
    this_boot = boot_id()
    newest = max(files, key=lambda p: p.stat().st_mtime)
    for p in files:
        res = {"file": str(p), **analyse(read(p))}
        if res.get("ended") == "POWER CUT" and res.get("boot") == this_boot:
            # a power cut means a reboot: a file of THIS boot cannot have ended in one
            if p == newest:
                res["ended"] = "RUNNING"
                res["verdict"] = "still running (this boot, the newest file)"
            else:
                res["ended"] = "KILLED"
                res["verdict"] = ("ended without a stop record on this same boot: the pipeline was killed (not a "
                                  "power cut, the Pi did not reboot)")
        results.append(res)
        if not args.json:
            print(f"{p.name}: up {res.get('up_s')} s at start, ran {res.get('ran_s')} s, {res.get('fires', 0)} fire "
                  f"command(s), {res.get('recoils', 0)} recoil(s), {res.get('no_recoils', 0)} no-recoil")
            print(f"  {res['verdict']}")
            if res.get("servo_after_cmd"):
                print("  servo: " + ", ".join(f"{op} {us if us is not None else ''}@{t:+.0f}ms".replace(" @", "@")
                                              for t, op, us in res["servo_after_cmd"]))
    if args.json:
        print(json.dumps(results, indent=1))
    cuts = sum(1 for r in results if r.get("ended") == "POWER CUT")
    crashes = sum(1 for r in results if r.get("ended") == "CRASH")
    if not args.json:
        print(f"{len(results)} run(s), {cuts} ended in a power cut, {crashes} in a crash")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
