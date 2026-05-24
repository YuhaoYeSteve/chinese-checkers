#!/usr/bin/env python3
"""
六角跳棋 - 游戏入口

基于 Pygame 的六角跳棋游戏。
"""

import sys
import pygame
from chinese_checkers.game import GameState
from chinese_checkers.ui import MainMenu, PlayerSelectMenu, GameScreen

# 窗口设置
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 700
FPS = 60

# 游戏场景
SCENE_MENU = "menu"
SCENE_PLAYER_SELECT = "player_select"
SCENE_GAME = "game"


class Game:
    """游戏主类"""

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("六角跳棋 - Chinese Checkers")
        self.clock = pygame.time.Clock()
        self.running = True
        self.scene = SCENE_MENU
        self.game_state: Optional[GameState] = None

        # 初始化菜单
        self.main_menu = MainMenu(
            self.screen,
            on_start=self._goto_player_select,
            on_quit=self._quit
        )
        self.player_select_menu: Optional[PlayerSelectMenu] = None
        self.game_screen: Optional[GameScreen] = None

    def _goto_menu(self) -> None:
        self.scene = SCENE_MENU
        self.game_screen = None
        self.game_state = None

    def _goto_player_select(self) -> None:
        self.scene = SCENE_PLAYER_SELECT
        self.player_select_menu = PlayerSelectMenu(
            self.screen,
            on_select=self._start_game,
            on_back=self._goto_menu
        )

    def _start_game(self, player_count: int) -> None:
        self.game_state = GameState(player_count=player_count)
        self.game_screen = GameScreen(
            self.screen,
            self.game_state,
            on_quit_to_menu=self._goto_menu
        )
        self.scene = SCENE_GAME

    def _quit(self) -> None:
        self.running = False

    def run(self) -> None:
        """游戏主循环"""
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0

            # 事件处理
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    continue

                if self.scene == SCENE_MENU:
                    self.main_menu.handle_event(event)
                elif self.scene == SCENE_PLAYER_SELECT and self.player_select_menu:
                    self.player_select_menu.handle_event(event)
                elif self.scene == SCENE_GAME and self.game_screen:
                    self.game_screen.handle_event(event)
                    # 游戏结束后点击返回菜单
                    if (self.game_screen.game_state.game_over and
                        event.type == pygame.MOUSEBUTTONDOWN):
                        self._goto_menu()

            # 更新
            if self.scene == SCENE_GAME and self.game_screen:
                self.game_screen.update(dt)

            # 渲染
            if self.scene == SCENE_MENU:
                self.main_menu.draw()
            elif self.scene == SCENE_PLAYER_SELECT and self.player_select_menu:
                self.player_select_menu.draw()
            elif self.scene == SCENE_GAME and self.game_screen:
                self.game_screen.draw()

            pygame.display.flip()

        pygame.quit()
        sys.exit()


def main():
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
