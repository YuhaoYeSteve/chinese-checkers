#!/usr/bin/env python3

def generate_hexagon(radius):
    positions = set()
    for q in range(-radius, radius + 1):
        r1 = max(-radius, -q - radius)
        r2 = min(radius, -q + radius)
        for r in range(r1, r2 + 1):
            positions.add((q, r))
    return positions

# 检查半径7的六边形
hex7 = generate_hexagon(7)
print(f'半径7六边形大小: {len(hex7)}')

# 如果减去6个尖端（半径7的尖端）
tips7 = {(0, -7), (7, -7), (7, 0), (0, 7), (-7, 7), (-7, 0)}
board7 = hex7 - tips7
print(f'半径7减尖端: {len(board7)}')

# 检查半径6减尖端
hex6 = generate_hexagon(6)
tips6 = {(0, -6), (6, -6), (6, 0), (0, 6), (-6, 6), (-6, 0)}
board6 = hex6 - tips6
print(f'半径6减尖端: {len(board6)}')

# 中心六边形（半径4）
center4 = generate_hexagon(4)
print(f'中心六边形(半径4): {len(center4)}')

# 角位置 = board - center
corners6 = board6 - center4
print(f'半径6棋盘的角位置: {len(corners6)}')

corners7 = board7 - center4
print(f'半径7棋盘的角位置: {len(corners7)}')

# 如果每个角10个位置，6个角共60个
# 中心61个，总计121个
# 所以角位置应该有60个
print(f'\n期望角位置数: 60')
print(f'半径6实际角位置: {len(corners6)}')
print(f'半径7实际角位置: {len(corners7)}')
