"""
六角跳棋游戏状态管理

负责：
- 游戏初始化（根据玩家数量创建棋盘、玩家、棋子）
- 回合管理
- 移动执行
- 胜负判定
- 历史记录
"""

from typing import List, Set, Tuple, Optional, Dict, Any
from .board import Board, Position
from .piece import Piece
from .player import Player, PLAYER_COLORS
from .rules import Rules


class GameState:
    """
    游戏状态管理类

    管理完整的游戏状态，包括棋盘、玩家、回合、历史记录等。
    """

    def __init__(self, player_count: int = 2):
        """
        初始化游戏状态

        Args:
            player_count: 玩家数量（2/3/4/6）
        """
        if player_count not in (2, 3, 4, 6):
            raise ValueError(f"不支持 {player_count} 人对局，仅支持 2/3/4/6 人")

        self._player_count: int = player_count
        self._board: Board = Board()
        self._rules: Rules = Rules(self._board)
        self._players: List[Player] = []
        self._current_player_id: int = 0
        self._game_over: bool = False
        self._winners: List[int] = []
        self._move_history: List[Dict[str, Any]] = []

        self._init_players()

    def _init_players(self) -> None:
        """初始化所有玩家及其棋子"""
        for i in range(self._player_count):
            color = PLAYER_COLORS[i]
            player = Player(i, color, f"玩家 {i + 1}")
            start_positions = Board.get_start_positions(self._player_count, i)
            for pos in start_positions:
                piece = Piece(pos, i, color)
                player.add_piece(piece)
            self._players.append(player)

    # --- Properties ---

    @property
    def player_count(self) -> int:
        """玩家数量"""
        return self._player_count

    @property
    def players(self) -> List[Player]:
        """所有玩家列表"""
        return self._players.copy()

    @property
    def board(self) -> Board:
        """棋盘实例"""
        return self._board

    @property
    def rules(self) -> Rules:
        """规则引擎实例"""
        return self._rules

    @property
    def current_player_id(self) -> int:
        """当前回合玩家ID"""
        return self._current_player_id

    @property
    def current_player(self) -> Player:
        """当前回合玩家"""
        return self._players[self._current_player_id]

    @property
    def game_over(self) -> bool:
        """游戏是否结束"""
        return self._game_over

    @property
    def winners(self) -> List[int]:
        """获胜玩家ID列表（按完成顺序）"""
        return self._winners.copy()

    @property
    def move_history(self) -> List[Dict[str, Any]]:
        """移动历史记录"""
        return self._move_history.copy()

    # --- 位置查询 ---

    def get_occupied_positions(self) -> Set[Position]:
        """获取所有被占据的位置集合"""
        occupied: Set[Position] = set()
        for player in self._players:
            for piece in player.pieces:
                occupied.add(piece.position)
        return occupied

    def get_piece_at(self, pos: Position) -> Optional[Piece]:
        """
        获取指定位置上的棋子

        Args:
            pos: 棋盘位置

        Returns:
            该位置上的棋子，如果没有则返回 None
        """
        for player in self._players:
            piece = player.get_piece_at(pos)
            if piece is not None:
                return piece
        return None

    def get_player_pieces(self, player_id: int) -> List[Piece]:
        """获取指定玩家的所有棋子"""
        return self._players[player_id].pieces

    # --- 移动相关 ---

    def get_valid_moves_for_piece(self, piece: Piece) -> Set[Position]:
        """
        获取指定棋子的所有合法移动位置

        Args:
            piece: 棋子

        Returns:
            合法目标位置集合
        """
        occupied = self.get_occupied_positions()
        # 移动时目标位置不能是当前棋子所在位置
        occupied.discard(piece.position)
        return self._rules.get_all_valid_moves(piece.position, occupied)

    def is_valid_move(self, piece: Piece, target: Position) -> bool:
        """
        判断移动是否合法

        Args:
            piece: 要移动的棋子
            target: 目标位置

        Returns:
            True 如果移动合法
        """
        if piece.player_id != self._current_player_id:
            return False
        occupied = self.get_occupied_positions()
        occupied.discard(piece.position)
        return self._rules.is_valid_move(piece.position, target, occupied)

    def move_piece(self, piece: Piece, target: Position) -> bool:
        """
        执行棋子移动

        Args:
            piece: 要移动的棋子
            target: 目标位置

        Returns:
            True 如果移动成功
        """
        if not self.is_valid_move(piece, target):
            return False

        from_pos = piece.position
        piece.move_to(target)

        # 记录历史
        self._move_history.append({
            'player_id': piece.player_id,
            'from': from_pos,
            'to': target,
            'piece': piece,
        })

        # 检查当前玩家是否获胜
        self._check_win(piece.player_id)

        return True

    def next_turn(self) -> None:
        """切换到下一玩家的回合"""
        if self._game_over:
            return

        # 找到下一个未获胜的玩家
        for _ in range(self._player_count):
            self._current_player_id = (self._current_player_id + 1) % self._player_count
            if self._current_player_id not in self._winners:
                break

        # 检查是否所有玩家都已获胜（只剩一个时也算结束）
        if len(self._winners) >= max(1, self._player_count - 1):
            self._game_over = True

    # --- 胜负判定 ---

    def _check_win(self, player_id: int) -> None:
        """检查指定玩家是否获胜"""
        if player_id in self._winners:
            return
        player = self._players[player_id]
        target_positions = Board.get_target_positions(self._player_count, player_id)
        if player.has_won(target_positions):
            self._winners.append(player_id)
            if len(self._winners) >= max(1, self._player_count - 1):
                self._game_over = True

    def has_player_won(self, player_id: int) -> bool:
        """检查指定玩家是否已经获胜"""
        return player_id in self._winners

    # --- 重置 ---

    def reset(self) -> None:
        """重置游戏状态"""
        self._current_player_id = 0
        self._game_over = False
        self._winners = []
        self._move_history = []
        self._players = []
        self._init_players()

    def __repr__(self) -> str:
        return f"GameState(players={self._player_count}, current={self._current_player_id}, over={self._game_over})"
