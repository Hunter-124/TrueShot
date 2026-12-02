"""The black box (app/blackbox.py): records reach a preallocated file within a flush, a run without a stop record
is read as a power cut, and the reader says where in the shot the power went."""

from __future__ import annotations

import time

import numpy as np

from trueshot.app.blackbox import BlackBox, read
from trueshot.tools.blackbox import analyse
from trueshot.types import ImuSample

G = 9.80665


def _wait(bb: BlackBox, kind: str, timeout: float = 5.0, **match) -> list[dict]:
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        recs = read(bb.path) if bb.path.exists() else []
        if any(r.get("k") == kind and all(r.get(k) == v for k, v in match.items()) for r in recs):
            return recs
        time.sleep(0.01)
    raise AssertionError(f"no {kind} record reached the file")


def _imu(t_ns: int, g: float) -> ImuSample:
    return ImuSample(t_ns=t_ns, gyro=np.zeros(3), accel=np.array([0.0, 0.0, g * G]))


def test_records_are_on_disk_without_a_close_and_the_file_is_preallocated(tmp_path):
    uv = tmp_path / "alarm"
    uv.write_text("0\n")
    bb = BlackBox(tmp_path / "bb", size_bytes=1 << 20, uv_path=str(uv))
    bb.start({"live": True})
    bb.event({"type": "fire", "cmd_t_ns": 1000, "t_ns": 1000})
    recs = _wait(bb, "ev")
    assert bb.path.stat().st_size == 1 << 20          # overwrites, never appends: fdatasync has no metadata to write
    assert recs[0]["k"] == "start" and recs[0]["live"] is True
    uv.write_text("1\n")                              # the Pi's under-voltage alarm rises
    recs = _wait(bb, "uv", alarm=1)
    assert [r["alarm"] for r in recs if r["k"] == "uv"] == [0, 1]
    # NOT closed: this is what a power cut leaves behind
    assert analyse(read(bb.path))["ended"] == "POWER CUT"
    bb.close()
    res = analyse(read(bb.path))
    assert res["ended"] == "clean stop"


def test_a_cut_after_the_recoil_and_a_cut_before_it_are_told_apart(tmp_path):
    def run(name: str, last_imu_ms: float, recoil_at_ms: float | None) -> dict:
        bb = BlackBox(tmp_path / name, size_bytes=1 << 20, uv_path=None, clock=lambda: 0)
        bb.start()
        cmd = 10_000_000_000
        bb.record({"k": "pwm", "op": "restart", "us": 1212.0, "m": cmd})
        bb.event({"type": "fire", "cmd_t_ns": cmd, "t_ns": cmd, "fire_delay_ms": 69.4, "m": cmd})
        samples = []
        t = 0.0
        while t <= last_imu_ms:
            g = 9.5 if recoil_at_ms is not None and recoil_at_ms <= t < recoil_at_ms + 10 else 1.0
            samples.append(_imu(cmd + int(t * 1e6), g))
            t += 2.0
        bb.imu(samples)
        bb.record({"k": "f", "m": cmd + int(last_imu_ms * 1e6)})
        _wait(bb, "f")
        bb._proc.kill()                              # the writer stops dead, no stop record: the power went
        bb._proc.join(5.0)
        return analyse(read(bb.path))

    after = run("after", 90.0, 66.0)
    assert after["ended"] == "POWER CUT" and after["recoil_at_ms"] == 66.0 and after["peak_g_after_cmd"] > 9
    assert "AFTER the recoil" in after["verdict"]
    assert after["servo_after_cmd"][0][1] == "restart"
    before = run("before", 30.0, None)
    assert before["recoil_at_ms"] is None and "before any recoil" in before["verdict"]
    assert before["cut_after_cmd_ms"] == 30.0


def test_a_torn_last_line_is_dropped(tmp_path):
    p = tmp_path / "x.bb"
    p.write_bytes(b'{"k":"start","m":1}\n{"k":"ev","type":"fi' + b"\0" * 64)
    assert [r["k"] for r in read(p)] == ["start"]


def test_the_pipeline_keeps_a_black_box_beside_its_log_file(tmp_path, monkeypatch):
    from test_pipeline import StallingSource, base_cfg  # noqa: PLC0415

    from trueshot.app.run import Pipeline  # noqa: PLC0415

    monkeypatch.setenv("TRUESHOT_LOG_FILE", str(tmp_path / "logs" / "run.log"))
    cfg, calib = base_cfg(tmp_path)
    pipe = Pipeline(cfg, calib, StallingSource(n_frames=2))
    try:
        pipe.start()
        assert pipe.blackbox is not None and pipe.blackbox.path.parent == tmp_path / "logs" / "blackbox"
        pipe._event({"type": "no_recoil", "t_ns": 5})
        _wait(pipe.blackbox, "ev")
    finally:
        pipe.close()
    recs = read(pipe.blackbox.path)
    assert recs[0]["k"] == "start" and recs[-1]["k"] == "stop"
    assert analyse(recs)["no_recoils"] == 1


def test_a_pipeline_that_dies_without_closing_is_a_crash_not_a_power_cut(tmp_path):
    bb = BlackBox(tmp_path / "bb", size_bytes=1 << 20, uv_path=None)
    bb.start()
    bb.event({"type": "arming", "armed": True})
    _wait(bb, "ev")
    bb._conn.close()                                 # what the OS does when the pipeline process dies
    bb._proc.join(5.0)
    res = analyse(read(bb.path))
    assert res["ended"] == "CRASH" and "not a power cut" in res["verdict"]
