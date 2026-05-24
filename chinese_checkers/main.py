import pygame
import sys
from .config import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, TITLE
from .game.state import GameState
from .ui.menu import MenuScreen, VictoryScreen
from .ui.game_screen import GameScreen


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        self.current_screen = None
        self.game_state = None
        self.game_screen = None
        self.victory_screen = None
        self._show_menu()

    def _show_menu(self):
        self.current_screen = MenuScreen(
            self.screen,
            on_start_game=self._start_game,
            on_quit=self._quit
        )

    def _start_game(self, player_count: int):
        self.game_state = GameState(player_count)
        self.game_screen = GameScreen(
            self.screen,
            self.game_state,
            on_return_menu=self._show_menu
        )
        self.current_screen = self.game_screen

    def _show_victory(self):
        self.victory_screen = VictoryScreen(
            self.screen,
            self.game_state.winners,
            self.game_state.players,
            on_return=self._show_menu
        )
        self.current_screen = self.victory_screen

    def _quit(self):
        self.running = False

    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    break
                if self.current_screen:
                    self.current_screen.handle_event(event)

            if not self.running:
                break

            # 更新游戏状态
            if self.current_screen == self.game_screen:
                self.game_screen.update()
                self.game_screen.update_animation(dt)
                if self.game_state.game_over and self.victory_screen is None:
                    self._show_victory()

            # 绘制
            if self.current_screen:
                self.current_screen.draw()

            pygame.display.flip()

        pygame.quit()
        sys.exit()


def main():
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
