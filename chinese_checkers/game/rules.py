from typing import List, Set, Tuple, Optional
from .board import Board, Position
from .piece import Piece


class RulesEngine:
    def __init__(self, board: Board):
        self.board = board

    def get_occupied_positions(self, all_pieces: List[Piece]) -> Set[Position]:
        return {piece.position for piece in all_pieces}

    def get_valid_moves(self, piece: Piece, all_pieces: List[Piece]) -> List[Position]:
        occupied = self.get_occupied_positions(all_pieces)
        moves = []

        # 单步移动（相邻空位）
        for neighbor in self.board.get_neighbors(piece.position):
            if neighbor not in occupied:
                moves.append(neighbor)

        # 跳跃移动（BFS找所有可达位置）
        jump_reachable = self.board.get_all_reachable_by_jump(piece.position, occupied)
        moves.extend(jump_reachable)

        return moves

    def is_valid_move(self, piece: Piece, new_position: Position, all_pieces: List[Piece]) -> bool:
        if new_position not in self.board.positions:
            return False
        valid_moves = self.get_valid_moves(piece, all_pieces)
        return new_position in valid_moves

    def check_winner(self, players, player_count: int) -> Optional[int]:
        from .player import Player
        for player in players:
            target_positions = self.board.get_target_positions(player_count, player.id)
            if player.has_won(target_positions):
                return player.id
        return None

    def get_all_player_pieces(self, players) -> List[Piece]:
        all_pieces = []
        for player in players:
            all_pieces.extend(player.pieces)
        return all_pieces
