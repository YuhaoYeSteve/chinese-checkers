#!/usr/bin/env python3
from chinese_checkers.game.board import _generate_hexagon

for r in [4, 5, 6]:
    h = _generate_hexagon(r)
    print(f'hex{r} size: {len(h)}')

print()
# 检查边界
hex6 = _generate_hexagon(6)
for pos in [(5,3), (5,2), (5,1), (5,0), (-5,-3), (-5,-2), (-5,-1), (-5,0)]:
    print(f'{pos} in hex6: {pos in hex6}, q+r={pos[0]+pos[1]}')
