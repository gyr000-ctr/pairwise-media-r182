"""行动值回合时钟（初始未实现，仅标准库）。"""


class TurnClock:
    """行动值回合时钟"""

    def __init__(self, actors):
        """构造：角色与基础间隔"""
        raise NotImplementedError

    def now(self):
        """当前时刻"""
        raise NotImplementedError

    def tick(self):
        """推进一格"""
        raise NotImplementedError

    def forecast(self, k):
        """预演 k 步"""
        raise NotImplementedError

    def set_delay(self, name, delay):
        """改间隔并重排"""
        raise NotImplementedError

    def advance_until(self, t):
        """推进到指定时刻"""
        raise NotImplementedError

    def history(self, k):
        """最近 k 条行动痕迹"""
        raise NotImplementedError
