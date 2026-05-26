from typing import List, Optional, Tuple
from .board import Board
from .piece import Piece
from .player import Player, PLAYER_COLORS
from .rules import RulesEngine

Position = Tuple[int, int]


class GameState:
    def __init__(self, player_count: int = 2):
        if player_count not in [2, 3, 4, 6]:
            raise ValueError("Player count must be 2, 3, 4, or 6")

        self.player_count = player_count
        self.board = Board()
        self.rules = RulesEngine(self.board)
        self.players: List[Player] = []
        self.current_player_idx = 0
        self.winner: Optional[int] = None
        self.winners: List[int] = []
        self.move_history: List[Tuple[int, Position, Position]] = []
        self.selected_piece: Optional[Piece] = None
        self.valid_moves: List[Position] = []
        self.game_over = False

        self._init_players()

    def _init_players(self):
        for i in range(self.player_count):
            color = PLAYER_COLORS[i]
            player = Player(i, f"玩家{i + 1}", color)
            start_positions = self.board.get_start_positions(self.player_count, i)
            for pos in start_positions:
                piece = Piece(i, pos, color)
                player.add_piece(piece)
            self.players.append(player)

    @property
    def current_player(self) -> Player:
        return self.players[self.current_player_idx]

    def select_piece(self, position: Position) -> bool:
        piece = self.current_player.get_piece_at(position)
        if piece is None:
            return False

        self.selected_piece = piece
        all_pieces = self.rules.get_all_player_pieces(self.players)
        self.valid_moves = self.rules.get_valid_moves(piece, all_pieces)
        return True

    def deselect_piece(self):
        self.selected_piece = None
        self.valid_moves = []

    def move_piece(self, new_position: Position) -> bool:
        if self.selected_piece is None:
            return False
        if new_position not in self.valid_moves:
            return False

        old_position = self.selected_piece.position
        self.selected_piece.move_to(new_position)
        self.move_history.append((self.current_player.id, old_position, new_position))

        self.deselect_piece()
        self._check_win()
        self._next_turn()
        return True

    def _check_win(self):
        for player in self.players:
            if player.id in self.winners:
                continue
            target_positions = self.board.get_target_positions(self.player_count, player.id)
            if player.has_won(target_positions):
                self.winners.append(player.id)
                if len(self.winners) == self.player_count - 1:
                    self.game_over = True
                    for p in self.players:
                        if p.id not in self.winners:
                            self.winners.append(p.id)
                            break

    def _next_turn(self):
        if self.game_over:
            return
        self.current_player_idx = (self.current_player_idx + 1) % self.player_count
        while self.players[self.current_player_idx].id in self.winners:
            self.current_player_idx = (self.current_player_idx + 1) % self.player_count

    def get_piece_at(self, position: Position) -> Optional[Piece]:
        for player in self.players:
            piece = player.get_piece_at(position)
            if piece is not None:
                return piece
        return None

    def get_all_pieces(self) -> List[Piece]:
        return self.rules.get_all_player_pieces(self.players)

    def is_current_player_piece(self, position: Position) -> bool:
        piece = self.get_piece_at(position)
        return piece is not None and piece.player_id == self.current_player.id

    def reset(self):
        self.__init__(self.player_count)
