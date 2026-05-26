#!/usr/bin/env python3
from chinese_checkers.game.board import ALL_BOARD_POSITIONS

# 中心六边形（半径4）
center_hex = set()
for q in range(-4, 5):
    r1 = max(-4, -q - 4)
    r2 = min(4, -q + 4)
    for r in range(r1, r2 + 1):
        center_hex.add((q, r))
print('中心六边形大小:', len(center_hex))

# 6个角的位置 = 总位置 - 中心六边形
corner_positions = ALL_BOARD_POSITIONS - center_hex
print('角位置数:', len(corner_positions))

# 按q+r的值分组
for s in range(-6, 7):
    layer = [p for p in corner_positions if p[0]+p[1] == s]
    if layer:
        print(f'层{s} (q+r={s}): {sorted(layer)}')

# 按象限分组
print('\n=== 按象限分组 ===')
north = [p for p in corner_positions if p[1] <= -2]
ne = [p for p in corner_positions if p[0] >= 2 and p[1] <= -1]
se = [p for p in corner_positions if p[0] >= 2 and p[1] >= 0]
south = [p for p in corner_positions if p[1] >= 2]
sw = [p for p in corner_positions if p[0] <= -2 and p[1] >= 1]
nw = [p for p in corner_positions if p[0] <= -2 and p[1] <= 0]

print('北:', sorted(north))
print('东北:', sorted(ne))
print('东南:', sorted(se))
print('南:', sorted(south))
print('西南:', sorted(sw))
print('西北:', sorted(nw))
