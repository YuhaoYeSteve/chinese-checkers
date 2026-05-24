from typing import Tuple

Position = Tuple[int, int]


class Piece:
    def __init__(self, player_id: int, position: Position, color: Tuple[int, int, int]):
        self.player_id = player_id
        self.position = position
        self.color = color
        self.is_selected = False

    @property
    def q(self) -> int:
        return self.position[0]

    @property
    def r(self) -> int:
        return self.position[1]

    def move_to(self, new_position: Position):
        self.position = new_position

    def __eq__(self, other):
        if not isinstance(other, Piece):
            return False
        return self.player_id == other.player_id and self.position == other.position

    def __hash__(self):
        return hash((self.player_id, self.position))

    def __repr__(self):
        return f"Piece(player={self.player_id}, pos={self.position})"
