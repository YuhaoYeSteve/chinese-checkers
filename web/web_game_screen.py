"""
游戏主画面（Web 版）

管理游戏内的所有交互和渲染。
"""

from browser import document, window
from chinese_checkers_game import GameState, Piece, Position
from canvas_renderer import CanvasRenderer


class WebGameScreen:
    """游戏主画面"""

    def __init__(self, canvas, game_state, on_quit_to_menu=None):
        self.canvas = canvas
        self.game_state = game_state
        self.renderer = CanvasRenderer(canvas, game_state.board)
        self.on_quit_to_menu = on_quit_to_menu

        self.selected_piece = None
        self.valid_moves = set()

        self._click_handler = None
        self._key_handler = None

    def start(self):
        self._click_handler = lambda ev: self._handle_click(ev)
        self._key_handler = lambda ev: self._handle_key(ev)
        self.canvas.bind("click", self._click_handler)
        document.bind("keydown", self._key_handler)

    def stop(self):
        if self._click_handler:
            self.canvas.unbind("click", self._click_handler)
        if self._key_handler:
            document.unbind("keydown", self._key_handler)

    def _handle_click(self, event):
        if self.game_state.game_over:
            if self.on_quit_to_menu:
                self.on_quit_to_menu()
            return

        rect = self.canvas.getBoundingClientRect()
        x = event.clientX - rect.left
        y = event.clientY - rect.top
        clicked_pos = self.renderer.get_position_at_pixel((x, y))

        if clicked_pos is None:
            self.selected_piece = None
            self.valid_moves = set()
            return

        # 检查是否点击了可移动位置
        if self.selected_piece and clicked_pos in self.valid_moves:
            if self.game_state.move_piece(self.selected_piece, clicked_pos):
                self.selected_piece = None
                self.valid_moves = set()
                self.game_state.next_turn()
            return

        # 检查是否点击了当前玩家的棋子
        piece = self.game_state.get_piece_at(clicked_pos)
        if piece and piece.player_id == self.game_state.current_player_id:
            self.selected_piece = piece
            self.valid_moves = self.game_state.get_valid_moves_for_piece(piece)
        else:
            self.selected_piece = None
            self.valid_moves = set()

    def _handle_key(self, event):
        if event.key == "Escape" and self.on_quit_to_menu:
            self.on_quit_to_menu()

    def update(self, dt):
        self.renderer.update_time(dt)

    def draw(self):
        self.renderer.render(self.game_state, self.selected_piece, self.valid_moves)
