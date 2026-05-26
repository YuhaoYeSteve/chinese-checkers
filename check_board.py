#!/usr/bin/env python3
import sys, os
project_root = os.path.dirname(os.path.abspath(__file__))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from chinese_checkers.game.board import CORNER_TRIANGLES, ALL_BOARD_POSITIONS

print('=== 检查重叠 ===')
all_positions = set()
overlaps = []
for i, triangle in enumerate(CORNER_TRIANGLES):
    for pos in triangle:
        if pos in all_positions:
            overlaps.append((pos, i))
        all_positions.add(pos)

if overlaps:
    print(f'发现重叠位置: {overlaps}')
else:
    print('无重叠 ✓')

print(f'\n总位置数: {len(all_positions)}')

for i, triangle in enumerate(CORNER_TRIANGLES):
    print(f'角{i}大小: {len(triangle)}')

print('\n=== 检查三角形是否在棋盘内 ===')
for i, triangle in enumerate(CORNER_TRIANGLES):
    invalid = [pos for pos in triangle if pos not in ALL_BOARD_POSITIONS]
    if invalid:
        print(f'角{i}有无效位置: {invalid}')
    else:
        print(f'角{i}: 所有位置有效 ✓')
