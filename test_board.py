import os
os.environ['SDL_VIDEODRIVER'] = 'dummy'
import pygame
pygame.init()

from chinese_checkers.game.board import Board, CORNER_TRIANGLES

board = Board()
print('Total positions:', len(board.positions))
print('Expected: 121')

for i, tri in enumerate(CORNER_TRIANGLES):
    print(f'Triangle {i} has {len(tri)} positions')

p0_start = board.get_start_positions(2, 0)
p1_start = board.get_start_positions(2, 1)
print('P0 start:', len(p0_start), 'positions')
print('P1 start:', len(p1_start), 'positions')

p0_target = board.get_target_positions(2, 0)
p1_target = board.get_target_positions(2, 1)
print('P0 target:', len(p0_target), 'positions')
print('P1 target:', len(p1_target), 'positions')

print('P0 target == P1 start:', p0_target == p1_start)
print('P1 target == P0 start:', p1_target == p0_start)

pygame.quit()
