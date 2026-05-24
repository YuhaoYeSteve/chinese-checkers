"""
六角跳棋玩家数据模型
"""

from typing import List, Set, Tuple, Optional
from .piece import Piece

# 轴向坐标: (q, r)
Position = Tuple[int, int]

# 6种玩家颜色配置（与规格说明一致）
PLAYER_COLORS = [
    "#ff0040",  # 玩家0: 红
    "#00ff80",  # 玩家1: 绿
    "#ffff00",  # 玩家2: 黄
    "#ff00ff",  # 玩家3: 紫
    "#00ffff",  # 玩家4: 青
    "#ff8000",  # 玩家5: 橙
]


class Player:
    """
    跳棋玩家类

    每个玩家有唯一ID、颜色、名称和棋子列表。
    """

    def __init__(self, player_id: int, color: str, name: str = ""):
        """
        初始化玩家

        Args:
            player_id: 玩家唯一ID（0-5）
            color: 玩家颜色（十六进制颜色字符串）
            name: 玩家名称（可选，默认自动生成）
        """
        self._id: int = player_id
        self._color: str = color
        self._name: str = name if name else f"玩家 {player_id + 1}"
        self._pieces: List[Piece] = []

    @property
    def id(self) -> int:
        """玩家ID"""
        return self._id

    @property
    def color(self) -> str:
        """玩家颜色"""
        return self._color

    @property
    def name(self) -> str:
        """玩家名称"""
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        """设置玩家名称"""
        self._name = value

    @property
    def pieces(self) -> List[Piece]:
        """玩家拥有的棋子列表"""
        return self._pieces.copy()

    @property
    def piece_count(self) -> int:
        """玩家棋子数量"""
        return len(self._pieces)

    def add_piece(self, piece: Piece) -> None:
        """
        添加棋子到玩家

        Args:
            piece: 要添加的棋子
        """
        self._pieces.append(piece)

    def remove_piece(self, piece: Piece) -> None:
        """
        从玩家移除棋子

        Args:
            piece: 要移除的棋子
        """
        if piece in self._pieces:
            self._pieces.remove(piece)

    def get_piece_at(self, position: Position) -> Optional[Piece]:
        """
        获取指定位置上的棋子

        Args:
            position: 棋盘位置 (q, r)

        Returns:
            该位置上的棋子，如果没有则返回 None
        """
        for piece in self._pieces:
            if piece.position == position:
                return piece
        return None

    def has_piece_at(self, position: Position) -> bool:
        """
        检查玩家是否在指定位置有棋子

        Args:
            position: 棋盘位置 (q, r)

        Returns:
            True 如果该位置有玩家的棋子
        """
        return self.get_piece_at(position) is not None

    def has_won(self, target_positions: Set[Position]) -> bool:
        """
        检查玩家是否获胜

        获胜条件：玩家所有棋子都位于目标位置集合中。

        Args:
            target_positions: 目标位置集合（胜利区域）

        Returns:
            True 如果所有棋子都在目标区域内
        """
        if not self._pieces:
            return False
        return all(piece.position in target_positions for piece in self._pieces)

    def get_pieces_in_target(self, target_positions: Set[Position]) -> List[Piece]:
        """
        获取已经到达目标区域的棋子列表

        Args:
            target_positions: 目标位置集合

        Returns:
            位于目标区域内的棋子列表
        """
        return [piece for piece in self._pieces if piece.position in target_positions]

    def get_pieces_not_in_target(self, target_positions: Set[Position]) -> List[Piece]:
        """
        获取尚未到达目标区域的棋子列表

        Args:
            target_positions: 目标位置集合

        Returns:
            不在目标区域内的棋子列表
        """
        return [piece for piece in self._pieces if piece.position not in target_positions]

    def __repr__(self) -> str:
        return f"Player(id={self._id}, name={self._name!r}, color={self._color}, pieces={self.piece_count})"
