"""SMPTE 丢帧时间码互转（初始未实现，仅标准库）。"""


class Timecode:
    """SMPTE 丢帧时间码互转"""

    def __init__(self, fps_num, fps_den):
        """构造：帧率分子分母"""
        raise NotImplementedError

    def nominal(self):
        """标称帧率"""
        raise NotImplementedError

    def is_drop(self):
        """是否丢帧"""
        raise NotImplementedError

    def to_tc(self, frames):
        """帧号转时间码"""
        raise NotImplementedError

    def to_frames(self, tc):
        """时间码转帧号"""
        raise NotImplementedError

    def shift(self, tc, delta):
        """按帧偏移"""
        raise NotImplementedError

    def to_bcd(self, frames):
        """帧号转 12M 四字节"""
        raise NotImplementedError

    def from_bcd(self, seq):
        """12M 四字节转帧号"""
        raise NotImplementedError
