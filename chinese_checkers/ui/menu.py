"""
菜单系统

主菜单和玩家数量选择界面。
"""

import pygame
from typing import Optional, Callable
from .components import Button, draw_title, draw_text, BG_COLOR


class MainMenu:
    """主菜单"""

    def __init__(self, screen: pygame.Surface,
                 on_start: Callable[[], None],
                 on_quit: Callable[[], None]):
        self.screen = screen
        self.on_start = on_start
        self.on_quit = on_quit

        w, h = screen.get_size()
        btn_w, btn_h = 200, 50
        center_x = w // 2 - btn_w // 2

        self.buttons = [
            Button(pygame.Rect(center_x, h // 2 - 30, btn_w, btn_h), "开始游戏", on_start),
            Button(pygame.Rect(center_x, h // 2 + 50, btn_w, btn_h), "退出", on_quit),
        ]

    def draw(self) -> None:
        self.screen.fill(BG_COLOR)
        w, h = self.screen.get_size()
        draw_title(self.screen, "六角跳棋", (w // 2, h // 3))
        draw_text(self.screen, "Chinese Checkers", (w // 2, h // 3 + 40),
                  color=(150, 150, 150), font_size=20, center=True)
        for btn in self.buttons:
            btn.draw(self.screen)

    def handle_event(self, event: pygame.event.Event) -> None:
        for btn in self.buttons:
            btn.handle_event(event)


class PlayerSelectMenu:
    """玩家数量选择菜单"""

    def __init__(self, screen: pygame.Surface,
                 on_select: Callable[[int], None],
                 on_back: Callable[[], None]):
        self.screen = screen
        self.on_select = on_select
        self.on_back = on_back

        w, h = screen.get_size()
        btn_w, btn_h = 160, 50
        options = [2, 3, 4, 6]
        start_y = h // 2 - 80
        gap = 70

        self.buttons = []
        for i, count in enumerate(options):
            rect = pygame.Rect(w // 2 - btn_w // 2, start_y + i * gap, btn_w, btn_h)
            self.buttons.append(
                Button(rect, f"{count} 人对局", lambda c=count: on_select(c))
            )

        self.back_button = Button(
            pygame.Rect(w // 2 - btn_w // 2, start_y + len(options) * gap + 20, btn_w, btn_h),
            "返回", on_back
        )

    def draw(self) -> None:
        self.screen.fill(BG_COLOR)
        w, h = self.screen.get_size()
        draw_title(self.screen, "选择对局人数", (w // 2, h // 4))
        for btn in self.buttons:
            btn.draw(self.screen)
        self.back_button.draw(self.screen)

    def handle_event(self, event: pygame.event.Event) -> None:
        for btn in self.buttons:
            btn.handle_event(event)
        self.back_button.handle_event(event)
