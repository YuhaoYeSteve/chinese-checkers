"""
六角跳棋 - Web 端入口（Brython）

基于 Brython 的六角跳棋游戏。
Python 负责游戏逻辑，JavaScript 负责 Canvas 渲染。
"""

from browser import document, window, html
from chinese_checkers_game import GameState

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 700

SCENE_MENU = "main-menu"
SCENE_PLAYER_SELECT = "player-select"
SCENE_GAME = "game-container"


def show_scene(scene_id):
    for sid in [SCENE_MENU, SCENE_PLAYER_SELECT, SCENE_GAME]:
        el = document[sid]
        if sid == scene_id:
            el.classList.add("active")
        else:
            el.classList.remove("active")
    overlay = document["game-over-overlay"]
    if overlay:
        overlay.classList.remove("active")


class WebGame:
    """游戏主类"""

    def __init__(self):
        self.running = True
        self.scene = SCENE_MENU
        self.game_state = None
        self.renderer = None
        self.selected_piece = None
        self.valid_moves = set()
        self._animation_id = None
        self._last_time = 0

        # 绑定按钮事件
        document["btn-start"].bind("click", lambda ev: self._goto_player_select())
        document["btn-quit"].bind("click", lambda ev: self._quit())

        for count in [2, 3, 4, 6]:
            btn = document[f"btn-players-{count}"]
            btn.bind("click", lambda ev, c=count: self._start_game(c))

        document["btn-back"].bind("click", lambda ev: self._goto_menu())

        # 初始化 Canvas
        canvas = document["game-canvas"]
        canvas.width = SCREEN_WIDTH
        canvas.height = SCREEN_HEIGHT

    def _goto_menu(self):
        self._stop_game_loop()
        self.game_state = None
        self.renderer = None
        self.selected_piece = None
        self.valid_moves = set()
        self.scene = SCENE_MENU
        show_scene(SCENE_MENU)

    def _goto_player_select(self):
        self.scene = SCENE_PLAYER_SELECT
        show_scene(SCENE_PLAYER_SELECT)

    def _start_game(self, player_count):
        self.game_state = GameState(player_count=player_count)
        canvas = document["game-canvas"]
        # 使用 JavaScript 的 CanvasRenderer
        self.renderer = window.CanvasRenderer(canvas, self.game_state.board)
        self.selected_piece = None
        self.valid_moves = set()
        self.scene = SCENE_GAME
        show_scene(SCENE_GAME)
        self._last_time = window.performance.now()
        self._game_loop(self._last_time)

    def _quit(self):
        self.running = False
        self._stop_game_loop()
        window.close()

    def _stop_game_loop(self):
        if self._animation_id is not None:
            window.cancelAnimationFrame(self._animation_id)
            self._animation_id = None

    def _handle_click(self, event):
        if not self.game_state or self.game_state.game_over:
            self._goto_menu()
            return

        rect = self.canvas.getBoundingClientRect()
        x = event.clientX - rect.left
        y = event.clientY - rect.top
        clicked_pos = self.renderer.getPositionAtPixel([x, y])

        if clicked_pos is None:
            self.selected_piece = None
            self.valid_moves = set()
            return

        # 检查是否点击了可移动位置
        if self.selected_piece and clicked_pos in self.valid_moves:
            if self.game_state.move_piece(self.selected_piece, tuple(clicked_pos)):
                self.selected_piece = None
                self.valid_moves = set()
                self.game_state.next_turn()
            return

        # 检查是否点击了当前玩家的棋子
        piece = self.game_state.get_piece_at(tuple(clicked_pos))
        if piece and piece.player_id == self.game_state.current_player_id:
            self.selected_piece = piece
            self.valid_moves = self.game_state.get_valid_moves_for_piece(piece)
        else:
            self.selected_piece = None
            self.valid_moves = set()

    def _handle_key(self, event):
        if event.key == "Escape":
            self._goto_menu()

    def _game_loop(self, timestamp):
        if not self.running or self.scene != SCENE_GAME:
            return

        dt = (timestamp - self._last_time) / 1000.0
        self._last_time = timestamp

        if self.renderer and self.game_state:
            self.renderer.updateTime(dt)
            self.renderer.render(
                self.game_state,
                self.selected_piece,
                self.valid_moves
            )

            # 检查游戏结束
            if self.game_state.game_over:
                overlay = document["game-over-overlay"]
                winners = self.game_state.winners
                if winners:
                    text = f"玩家 {winners[0] + 1} 获胜!"
                else:
                    text = "游戏结束!"
                document["game-over-text"].textContent = text
                overlay.classList.add("active")

        self._animation_id = window.requestAnimationFrame(
            lambda ts: self._game_loop(ts)
        )


def main():
    game = WebGame()


main()
