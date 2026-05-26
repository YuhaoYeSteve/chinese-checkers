"""
六角跳棋玩家数据模型
"""

from .piece import Piece

Position = tuple

PLAYER_COLORS = [
    "#ff0040",
    "#00ff80",
    "#ffff00",
    "#ff00ff",
    "#00ffff",
    "#ff8000",
]


class Player:
    """
    跳棋玩家类

    每个玩家有唯一ID、颜色、名称和棋子列表。
    """

    def __init__(self, player_id, color, name=""):
        """
        初始化玩家

        Args:
            player_id: 玩家唯一ID（0-5）
            color: 玩家颜色（十六进制颜色字符串）
            name: 玩家名称（可选，默认自动生成）
        """
        self._id = player_id
        self._color = color
        self._name = name if name else f"玩家 {player_id + 1}"
        self._pieces = []

    @property
    def id(self):
        """玩家ID"""
        return self._id

    @property
    def color(self):
        """玩家颜色"""
        return self._color

    @property
    def name(self):
        """玩家名称"""
        return self._name

    @name.setter
    def name(self, value):
        """设置玩家名称"""
        self._name = value

    @property
    def pieces(self):
        """玩家拥有的棋子列表"""
        return self._pieces.copy()

    @property
    def piece_count(self):
        """玩家棋子数量"""
        return len(self._pieces)

    def add_piece(self, piece):
        """
        添加棋子到玩家

        Args:
            piece: 要添加的棋子
        """
        self._pieces.append(piece)

    def remove_piece(self, piece):
        """
        从玩家移除棋子

        Args:
            piece: 要移除的棋子
        """
        if piece in self._pieces:
            self._pieces.remove(piece)

    def get_piece_at(self, position):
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

    def has_piece_at(self, position):
        """
        检查玩家是否在指定位置有棋子

        Args:
            position: 棋盘位置 (q, r)

        Returns:
            True 如果该位置有玩家的棋子
        """
        return self.get_piece_at(position) is not None

    def has_won(self, target_positions):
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

    def get_pieces_in_target(self, target_positions):
        """
        获取已经到达目标区域的棋子列表

        Args:
            target_positions: 目标位置集合

        Returns:
            位于目标区域内的棋子列表
        """
        return [piece for piece in self._pieces if piece.position in target_positions]

    def get_pieces_not_in_target(self, target_positions):
        """
        获取尚未到达目标区域的棋子列表

        Args:
            target_positions: 目标位置集合

        Returns:
            不在目标区域内的棋子列表
        """
        return [piece for piece in self._pieces if piece.position not in target_positions]

    def __repr__(self):
        return f"Player(id={self._id}, name={self._name!r}, color={self._color}, pieces={self.piece_count})"
