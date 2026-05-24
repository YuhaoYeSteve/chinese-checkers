"""
游戏主画面

管理游戏内的所有交互和渲染。
"""

import pygame
from typing import Optional, Set, Tuple
from chinese_checkers.game import GameState, Piece, Position
from .renderer import Renderer
from .components import draw_text, BG_COLOR


class GameScreen:
    """游戏主画面"""

    def __init__(self, screen: pygame.Surface, game_state: GameState,
                 on_quit_to_menu: Optional[callable] = None):
        self.screen = screen
        self.game_state = game_state
        self.renderer = Renderer(screen, game_state.board)
        self.on_quit_to_menu = on_quit_to_menu

        self.selected_piece: Optional[Piece] = None
        self.valid_moves: Set[Position] = set()

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self._handle_click(event.pos)
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE and self.on_quit_to_menu:
                self.on_quit_to_menu()

    def _handle_click(self, pos: Tuple[int, int]) -> None:
        """处理鼠标点击"""
        if self.game_state.game_over:
            return

        clicked_pos = self.renderer.get_position_at_pixel(pos)
        if clicked_pos is None:
            # 点击空白处，取消选择
            self.selected_piece = None
            self.valid_moves = set()
            return

        # 检查是否点击了可移动位置
        if self.selected_piece and clicked_pos in self.valid_moves:
            # 执行移动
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

    def update(self, dt: float) -> None:
        """更新动画"""
        self.renderer.update_time(dt)

    def draw(self) -> None:
        """渲染游戏画面"""
        self.renderer.render(self.game_state, self.selected_piece, self.valid_moves)

        # 绘制操作提示
        if not self.game_state.game_over:
            draw_text(self.screen, "点击棋子选择，再点击目标位置移动",
                      (20, self.screen.get_height() - 40),
                      color=(150, 150, 150), font_size=18)
            draw_text(self.screen, "ESC 返回菜单",
                      (self.screen.get_width() - 150, self.screen.get_height() - 40),
                      color=(150, 150, 150), font_size=18)
        else:
            # 游戏结束提示
            w = self.screen.get_width()
            h = self.screen.get_height()
            overlay = pygame.Surface((w, h), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            self.screen.blit(overlay, (0, 0))

            winners = self.game_state.winners
            if winners:
                text = f"玩家 {winners[0] + 1} 获胜!"
            else:
                text = "游戏结束!"
            draw_text(self.screen, text, (w // 2, h // 2 - 30),
                      color=(255, 215, 0), font_size=48, center=True)
            draw_text(self.screen, "点击任意处返回菜单", (w // 2, h // 2 + 30),
                      color=(200, 200, 200), font_size=24, center=True)
