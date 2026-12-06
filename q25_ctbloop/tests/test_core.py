import math
import time

import pytest

import q25_ctbloop as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def clock(acts):
    return pkg.TurnClock(acts)


def perf():
    acts = [("u%03d" % i, 0.5 + 0.01 * i) for i in range(200)]
    c = pkg.TurnClock(acts)
    t0 = time.perf_counter()
    for _ in range(20000):
        c.tick()
    return (time.perf_counter() - t0) < 0.8


CASES = [
    ("首个行动者", lambda: clock([("a", 1.0), ("b", 1.5)]).tick() == "a"),
    ("七步顺序", lambda: [((lambda c: [c.tick() for _ in range(7)])(clock([("a", 1.0), ("b", 1.5)])))][0] == ["a", "b", "a", "a", "b", "a", "b"]),
    ("预演一致", lambda: clock([("a", 1.0), ("b", 1.5)]).forecast(7) == ["a", "b", "a", "a", "b", "a", "b"]),
    ("预演不改状态", lambda: ((lambda c: (c.forecast(5), c.now(), c.tick()))(clock([("a", 1.0), ("b", 1.5)]))[1:]) == (0.0, "a")),
    ("时刻推进", lambda: ((lambda c: (c.tick(), c.now()))(clock([("a", 1.0), ("b", 1.5)]))) == ("a", 1.0)),
    ("推进到指定时刻", lambda: clock([("a", 1.0), ("b", 1.5)]).advance_until(2.0) == [("a", 1.0), ("b", 1.5), ("a", 2.0)]),
    ("推进不越界", lambda: ((lambda c: (c.advance_until(1.2), c.now()))(clock([("a", 1.0), ("b", 1.5)]))) == ([("a", 1.0)], 1.0)),
    ("回退时刻报错", lambda: bad(lambda: (lambda c: (c.advance_until(2.0), c.advance_until(1.0)))(clock([("a", 1.0)])))),
    ("取最近痕迹", lambda: ((lambda c: ([c.tick() for _ in range(3)], c.history(2)))(clock([("a", 1.0)])))[1] == [("a", 2.0), ("a", 3.0)]),
    ("取零条痕迹", lambda: clock([("a", 1.0)]).history(0) == []),
    ("改间隔后重排", lambda: ((lambda c: (c.set_delay("b", 0.25), c.tick()))(clock([("a", 1.0), ("b", 1.5)]))) == (None, "b")),
    ("名字重复", lambda: bad(lambda: clock([("a", 1.0), ("a", 2.0)]))),
    ("间隔非法", lambda: bad(lambda: clock([])) and bad(lambda: clock([("a", 0)])) and bad(lambda: clock([("a", -1)]))),
    ("未知角色与负痕迹", lambda: bad(lambda: clock([("a", 1.0)]).set_delay("zz", 2.0)) and bad(lambda: clock([("a", 1.0)]).history(-1)) and bad(lambda: clock([("a", 1.0)]).forecast(-1))),
    ("两万步性能", lambda: perf()),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
