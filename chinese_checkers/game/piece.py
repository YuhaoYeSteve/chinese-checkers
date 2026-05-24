"""
六角跳棋棋子数据模型
"""

from typing import Tuple, Optional

# 轴向坐标: (q, r)
Position = Tuple[int, int]


class Piece:
    """
    跳棋棋子类

    每个棋子有位置、所属玩家ID和颜色属性。
    """

    def __init__(self, position: Position, player_id: int, color: str):
        """
        初始化棋子

        Args:
            position: 初始位置 (q, r)
            player_id: 所属玩家ID
            color: 棋子颜色（十六进制颜色字符串，如 '#ff0040'）
        """
        self._position: Position = position
        self._player_id: int = player_id
        self._color: str = color

    @property
    def position(self) -> Position:
        """棋子当前位置"""
        return self._position

    @property
    def player_id(self) -> int:
        """所属玩家ID"""
        return self._player_id

    @property
    def color(self) -> str:
        """棋子颜色"""
        return self._color

    @property
    def q(self) -> int:
        """轴向坐标 q"""
        return self._position[0]

    @property
    def r(self) -> int:
        """轴向坐标 r"""
        return self._position[1]

    def move_to(self, new_position: Position) -> None:
        """
        移动棋子到新位置

        Args:
            new_position: 目标位置 (q, r)
        """
        self._position = new_position

    def __repr__(self) -> str:
        return f"Piece(pos={self._position}, player={self._player_id}, color={self._color})"

    def __eq__(self, other: object) -> bool:
        """判断两个棋子是否相同（基于位置和玩家ID）"""
        if not isinstance(other, Piece):
            return NotImplemented
        return (self._position == other._position and
                self._player_id == other._player_id)

    def __hash__(self) -> int:
        """支持将Piece用作字典键或放入集合"""
        return hash((self._position, self._player_id))
