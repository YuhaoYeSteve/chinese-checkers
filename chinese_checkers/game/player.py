from typing import List, Optional, Tuple
from .piece import Piece

Position = Tuple[int, int]

PLAYER_COLORS = [
    (255, 0, 64),       # 玩家0 - 红 #ff0040
    (0, 255, 128),      # 玩家1 - 绿 #00ff80
    (255, 255, 0),      # 玩家2 - 黄 #ffff00
    (255, 0, 255),      # 玩家3 - 紫 #ff00ff
    (0, 255, 255),      # 玩家4 - 青 #00ffff
    (255, 128, 0),      # 玩家5 - 橙 #ff8000
]


class Player:
    def __init__(self, player_id: int, name: str, color: Tuple[int, int, int]):
        self.id = player_id
        self.name = name
        self.color = color
        self.pieces: List[Piece] = []

    def add_piece(self, piece: Piece):
        self.pieces.append(piece)

    def remove_piece(self, piece: Piece):
        if piece in self.pieces:
            self.pieces.remove(piece)

    def get_piece_at(self, position: Position) -> Optional[Piece]:
        for piece in self.pieces:
            if piece.position == position:
                return piece
        return None

    def has_piece_at(self, position: Position) -> bool:
        return self.get_piece_at(position) is not None

    def has_won(self, target_positions: List[Position]) -> bool:
        target_set = set(target_positions)
        for piece in self.pieces:
            if piece.position not in target_set:
                return False
        return True

    def get_pieces_in_target(self, target_positions: List[Position]) -> List[Piece]:
        target_set = set(target_positions)
        return [p for p in self.pieces if p.position in target_set]

    def get_pieces_not_in_target(self, target_positions: List[Position]) -> List[Piece]:
        target_set = set(target_positions)
        return [p for p in self.pieces if p.position not in target_set]

    @property
    def piece_count(self) -> int:
        return len(self.pieces)

    def __repr__(self):
        return f"Player(id={self.id}, name={self.name}, pieces={len(self.pieces)})"
