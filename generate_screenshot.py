import os
os.environ['SDL_VIDEODRIVER'] = 'dummy'
import pygame
pygame.init()
screen = pygame.display.set_mode((1200, 800))

from chinese_checkers.game.state import GameState
from chinese_checkers.ui.renderer import Renderer

# 生成高质量截图
renderer = Renderer(screen)
state = GameState(2)

# 模拟一些移动让棋盘更有趣
state.select_piece((0, -4))
if state.valid_moves:
    state.move_piece(state.valid_moves[0])

state.select_piece((0, 4))
if state.valid_moves:
    state.move_piece(state.valid_moves[0])

state.select_piece((1, -4))
if state.valid_moves:
    state.move_piece(state.valid_moves[0])

# 重新渲染
renderer.draw_background()
renderer.draw_board(state.valid_moves, state.selected_piece)
renderer.draw_pieces(state.get_all_pieces(), state.current_player.id)
pygame.display.flip()

pygame.image.save(screen, 'screenshot.png')
print('Saved screenshot.png')
pygame.quit()
