import pygame
from typing import Optional
from .renderer import Renderer
from .components import Button, Label, Panel
from ..config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_BG, COLOR_TEXT, COLOR_TEXT_DIM,
    COLOR_ACCENT, COLOR_BUTTON, COLOR_BUTTON_HOVER
)
from ..game.state import GameState


class GameScreen:
    def __init__(self, screen: pygame.Surface, game_state: GameState,
                 on_return_menu: callable):
        self.screen = screen
        self.game_state = game_state
        self.on_return_menu = on_return_menu
        self.renderer = Renderer(screen)
        self.font_medium = pygame.font.SysFont("microsoftyahei", 24)
        self.font_small = pygame.font.SysFont("microsoftyahei", 18)
        self._init_ui()

    def _init_ui(self):
        # 当前回合信息
        self.turn_label = Label(20, 20, "", self.font_medium, COLOR_TEXT)
        self.info_label = Label(20, 55, "点击棋子选择，再点击目标位置移动",
                                self.font_small, COLOR_TEXT_DIM)

        # 返回菜单按钮
        self.btn_menu = Button(SCREEN_WIDTH - 150, 20, 130, 40, "主菜单",
                               self.font_small, self.on_return_menu,
                               COLOR_BUTTON, COLOR_BUTTON_HOVER)

        # 玩家信息面板
        self.player_panels = []
        panel_y = 100
        for i, player in enumerate(self.game_state.players):
            label = Label(20, panel_y + i * 35, f"{player.name}: 0/10",
                          self.font_small, player.color)
            self.player_panels.append(label)

    def update(self):
        player = self.game_state.current_player
        target_count = len(self.game_state.board.get_target_positions(
            self.game_state.player_count, player.id))
        in_target = len(player.get_pieces_in_target(
            self.game_state.board.get_target_positions(
                self.game_state.player_count, player.id)))
        self.turn_label.set_text(
            f"当前回合: {player.name}"
        )

        for i, player in enumerate(self.game_state.players):
            target = self.game_state.board.get_target_positions(
                self.game_state.player_count, player.id)
            in_t = len(player.get_pieces_in_target(target))
            self.player_panels[i].set_text(
                f"{player.name}: {in_t}/{len(target)}"
            )

    def handle_event(self, event: pygame.event.Event):
        self.btn_menu.handle_event(event)

        if self.game_state.game_over:
            return

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # 左键
                hex_pos = self.renderer.get_hex_at_pixel(*event.pos)
                if hex_pos is not None:
                    self._handle_click(hex_pos)

    def _handle_click(self, hex_pos):
        if self.game_state.selected_piece is None:
            # 选择棋子
            if self.game_state.is_current_player_piece(hex_pos):
                self.game_state.select_piece(hex_pos)
        else:
            # 尝试移动
            if hex_pos in self.game_state.valid_moves:
                self.game_state.move_piece(hex_pos)
            elif self.game_state.is_current_player_piece(hex_pos):
                # 切换选中的棋子
                self.game_state.select_piece(hex_pos)
            else:
                # 取消选择
                self.game_state.deselect_piece()

    def draw(self):
        self.renderer.draw_background()
        self.renderer.draw_board(
            self.game_state.valid_moves,
            self.game_state.selected_piece
        )
        self.renderer.draw_pieces(
            self.game_state.get_all_pieces(),
            self.game_state.current_player.id
        )

        # UI元素
        self.turn_label.draw(self.screen)
        self.info_label.draw(self.screen)
        self.btn_menu.draw(self.screen)
        for label in self.player_panels:
            label.draw(self.screen)

    def update_animation(self, dt: float):
        self.renderer.update(dt)
