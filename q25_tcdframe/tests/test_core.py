import math
import time

import pytest

import q25_tcdframe as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def perf():
    t = pkg.Timecode(30000, 1001)
    t0 = time.perf_counter()
    for n in range(80000):
        t.from_bcd(t.to_bcd(n % 200000))
    return (time.perf_counter() - t0) < 0.4


CASES = [
    ("零帧", lambda: pkg.Timecode(30000, 1001).to_tc(0) == "00:00:00;00"),
    ("整分钟跳过两个编号", lambda: pkg.Timecode(30000, 1001).to_tc(1800) == "00:01:00;02"),
    ("第十分钟不丢", lambda: pkg.Timecode(30000, 1001).to_tc(17982) == "00:10:00;00"),
    ("一小时帧数", lambda: pkg.Timecode(30000, 1001).to_frames("01:00:00;00") == 107892),
    ("整分钟反查", lambda: pkg.Timecode(30000, 1001).to_frames("00:01:00;02") == 1800),
    ("丢帧往返", lambda: all(pkg.Timecode(30000, 1001).to_frames(pkg.Timecode(30000, 1001).to_tc(n)) == n for n in (0, 1, 1799, 1800, 17981, 17982, 107892, 2589407))),
    ("59.94 丢四帧", lambda: pkg.Timecode(60000, 1001).to_tc(3600) == "00:01:00;04" and pkg.Timecode(60000, 1001).to_frames("00:01:00;04") == 3600),
    ("25fps 非丢帧", lambda: pkg.Timecode(25, 1).to_tc(1500) == "00:01:00:00" and pkg.Timecode(25, 1).to_frames("01:00:00:00") == 90000),
    ("23.976 非丢帧", lambda: pkg.Timecode(24000, 1001).to_tc(1440) == "00:01:00:00" and pkg.Timecode(24000, 1001).is_drop() is False),
    ("不存在的丢帧时间码", lambda: bad(lambda: pkg.Timecode(30000, 1001).to_frames("00:01:00;00"))),
    ("24 小时边界", lambda: pkg.Timecode(30000, 1001).to_tc(2589407) == "23:59:59;29" and bad(lambda: pkg.Timecode(30000, 1001).to_tc(2589408))),
    ("按帧偏移", lambda: pkg.Timecode(25, 1).shift("00:00:59:24", 1) == "00:01:00:00" and bad(lambda: pkg.Timecode(25, 1).shift("00:00:00:00", -1))),
    ("BCD 字节布局", lambda: pkg.Timecode(30000, 1001).to_bcd(1800) == (0x42, 0x00, 0x01, 0x00) and pkg.Timecode(30000, 1001).to_bcd(0) == (0x40, 0x00, 0x00, 0x00)),
    ("BCD 往返与非法组", lambda: all(pkg.Timecode(30000, 1001).from_bcd(pkg.Timecode(30000, 1001).to_bcd(n)) == n for n in (0, 1800, 17982, 107892, 2589407)) and bad(lambda: pkg.Timecode(30000, 1001).from_bcd((0x42, 0x0A, 0x01, 0x00))) and bad(lambda: pkg.Timecode(25, 1).from_bcd((0x40, 0x00, 0x00, 0x00)))),
    ("十万次 BCD 往返性能", lambda: perf()),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
