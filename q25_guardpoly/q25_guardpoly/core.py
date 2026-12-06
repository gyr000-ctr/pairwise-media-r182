"""XR 游玩区多边形边界（初始未实现，仅标准库）。"""


class Boundary:
    """XR 游玩区多边形边界"""

    def __init__(self, points, holes=None):
        """构造：外轮廓与洞"""
        raise NotImplementedError

    def area(self):
        """扣除洞之后的面积"""
        raise NotImplementedError

    def contains(self, p):
        """点是否在区内"""
        raise NotImplementedError

    def nearest(self, p):
        """边界最近点与距离"""
        raise NotImplementedError

    def is_convex(self):
        """外轮廓是否凸"""
        raise NotImplementedError
