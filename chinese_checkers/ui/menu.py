import pygame
from typing import Callable, Optional
from .components import Button, Label, Panel
from ..config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_BG, COLOR_TEXT, COLOR_ACCENT,
    COLOR_BUTTON, COLOR_BUTTON_HOVER
)


class MenuScreen:
    def __init__(self, screen: pygame.Surface, on_start_game: Callable,
                 on_quit: Callable):
        self.screen = screen
        self.on_start_game = on_start_game
        self.on_quit = on_quit
        self.font_large = pygame.font.SysFont("microsoftyahei", 48)
        self.font_medium = pygame.font.SysFont("microsoftyahei", 28)
        self.font_small = pygame.font.SysFont("microsoftyahei", 20)
        self.player_count = 2
        self.buttons = []
        self._init_ui()

    def _init_ui(self):
        center_x = SCREEN_WIDTH // 2
        start_y = 280
        button_width = 280
        button_height = 50
        spacing = 70

        # 标题
        self.title_label = Label(center_x, 120, "六角跳棋", self.font_large,
                                 COLOR_ACCENT, center=True)
        self.subtitle_label = Label(center_x, 180, "Chinese Checkers",
                                    self.font_medium, COLOR_TEXT, center=True)

        # 玩家数量选择
        self.player_label = Label(center_x, 240, "选择玩家人数: 2人",
                                  self.font_small, COLOR_TEXT, center=True)

        # 玩家数量按钮
        self.btn_2p = Button(center_x - 160, start_y, 100, 40, "2人",
                             self.font_small, lambda: self._set_players(2),
                             COLOR_ACCENT, COLOR_BUTTON_HOVER)
        self.btn_3p = Button(center_x - 50, start_y, 100, 40, "3人",
                             self.font_small, lambda: self._set_players(3),
                             COLOR_BUTTON, COLOR_BUTTON_HOVER)
        self.btn_4p = Button(center_x + 60, start_y, 100, 40, "4人",
                             self.font_small, lambda: self._set_players(4),
                             COLOR_BUTTON, COLOR_BUTTON_HOVER)
        self.btn_6p = Button(center_x + 170, start_y, 100, 40, "6人",
                             self.font_small, lambda: self._set_players(6),
                             COLOR_BUTTON, COLOR_BUTTON_HOVER)

        # 开始游戏按钮
        self.btn_start = Button(center_x - button_width // 2, start_y + spacing * 1.5,
                                button_width, button_height, "开始游戏",
                                self.font_medium, self._start_game,
                                COLOR_ACCENT, (255, 120, 160))

        # 退出按钮
        self.btn_quit = Button(center_x - button_width // 2, start_y + spacing * 2.8,
                               button_width, button_height, "退出游戏",
                               self.font_medium, self.on_quit,
                               COLOR_BUTTON, COLOR_BUTTON_HOVER)

        self.buttons = [
            self.btn_2p, self.btn_3p, self.btn_4p, self.btn_6p,
            self.btn_start, self.btn_quit
        ]

    def _set_players(self, count: int):
        self.player_count = count
        self.player_label.set_text(f"选择玩家人数: {count}人")
        colors = [COLOR_BUTTON, COLOR_BUTTON, COLOR_BUTTON, COLOR_BUTTON]
        idx = {2: 0, 3: 1, 4: 2, 6: 3}[count]
        colors[idx] = COLOR_ACCENT
        self.btn_2p.color = colors[0]
        self.btn_3p.color = colors[1]
        self.btn_4p.color = colors[2]
        self.btn_6p.color = colors[3]

    def _start_game(self):
        self.on_start_game(self.player_count)

    def handle_event(self, event: pygame.event.Event):
        for button in self.buttons:
            button.handle_event(event)

    def draw(self):
        self.screen.fill(COLOR_BG)
        self.title_label.draw(self.screen)
        self.subtitle_label.draw(self.screen)
        self.player_label.draw(self.screen)
        for button in self.buttons:
            button.draw(self.screen)


class VictoryScreen:
    def __init__(self, screen: pygame.Surface, winners: list, players: list,
                 on_return: Callable):
        self.screen = screen
        self.winners = winners
        self.players = players
        self.on_return = on_return
        self.font_large = pygame.font.SysFont("microsoftyahei", 48)
        self.font_medium = pygame.font.SysFont("microsoftyahei", 28)
        self.font_small = pygame.font.SysFont("microsoftyahei", 20)
        self._init_ui()

    def _init_ui(self):
        center_x = SCREEN_WIDTH // 2
        panel_width = 500
        panel_height = 400
        panel_x = center_x - panel_width // 2
        panel_y = 200

        self.panel = Panel(panel_x, panel_y, panel_width, panel_height)

        self.title_label = Label(center_x, panel_y + 40, "游戏结束!",
                                 self.font_large, COLOR_ACCENT, center=True)

        # 排名显示
        self.rank_labels = []
        y_offset = panel_y + 120
        for i, player_id in enumerate(self.winners):
            player = self.players[player_id]
            rank_text = f"第{i + 1}名: {player.name}"
            label = Label(center_x, y_offset + i * 50, rank_text,
                          self.font_medium, player.color, center=True)
            self.rank_labels.append(label)

        self.btn_return = Button(center_x - 120, panel_y + panel_height - 80,
                                 240, 50, "返回主菜单",
                                 self.font_medium, self.on_return,
                                 COLOR_ACCENT, (255, 120, 160))

    def handle_event(self, event: pygame.event.Event):
        self.btn_return.handle_event(event)

    def draw(self):
        self.panel.draw(self.screen)
        self.title_label.draw(self.screen)
        for label in self.rank_labels:
            label.draw(self.screen)
        self.btn_return.draw(self.screen)
