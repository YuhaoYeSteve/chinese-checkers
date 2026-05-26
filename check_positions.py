#!/usr/bin/env python3
from chinese_checkers.game.board import ALL_BOARD_POSITIONS

# 中心六边形（半径4）
center = set()
for q in range(-4, 5):
    r1 = max(-4, -q - 4)
    r2 = min(4, -q + 4)
    for r in range(r1, r2 + 1):
        center.add((q, r))

print('中心六边形大小:', len(center))

# 检查边界点
for p in [(4,3), (4,2), (3,3), (3,2), (2,3), (4,1), (5,0), (5,1), (5,-1), (5,-2), (5,-3)]:
    in_center = p in center
    in_board = p in ALL_BOARD_POSITIONS
    print(f'{p}: 在中心={in_center}, 在棋盘={in_board}, q+r={p[0]+p[1]}')

print()
# 东南角应该包含哪些位置？
# 从 analyze_board.py 的输出:
# 层5: [(-1,6), (0,5), (1,4), (2,3), (3,2), (4,1), (5,0), (6,-1)]
# 层6: [(1,5), (2,4), (3,3), (4,2), (5,1)]

# 东南角的位置应该在 q >= 2 且 r >= 0 的区域，但排除中心六边形
se_candidates = [p for p in ALL_BOARD_POSITIONS if p[0] >= 2 and p[1] >= 0 and p not in center]
print('东南角候选:', sorted(se_candidates))

# 西北角的位置应该在 q <= -2 且 r <= 0 的区域，但排除中心六边形
nw_candidates = [p for p in ALL_BOARD_POSITIONS if p[0] <= -2 and p[1] <= 0 and p not in center]
print('西北角候选:', sorted(nw_candidates))
