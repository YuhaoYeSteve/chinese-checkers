#!/usr/bin/env python3
from chinese_checkers.game.board import ALL_BOARD_POSITIONS

def generate_hexagon(radius):
    positions = set()
    for q in range(-radius, radius + 1):
        r1 = max(-radius, -q - radius)
        r2 = min(radius, -q + radius)
        for r in range(r1, r2 + 1):
            positions.add((q, r))
    return positions

# 中心六边形（半径4）
center4 = generate_hexagon(4)

# 角位置
corners = ALL_BOARD_POSITIONS - center4
print(f'角位置总数: {len(corners)}')

# 打印所有角位置，按q排序
print('\n所有角位置:')
for pos in sorted(corners):
    q, r = pos
    s = q + r
    print(f'  {pos}, q+r={s}')

# 基于坐标范围手动分组
# 北角: q 接近 0, r 为负
north = set()
# 东北角: q 为正, r 为负, |q| ~ |r|
ne = set()
# 东南角: q 为正, r 为正或0
se = set()
# 南角: q 接近 0, r 为正
south = set()
# 西南角: q 为负, r 为正, |q| ~ |r|
sw = set()
# 西北角: q 为负, r 为负或0
nw = set()

for pos in corners:
    q, r = pos
    s = q + r
    
    # 使用更精确的条件
    if r <= -2 and q <= 2 and s <= -4:
        north.add(pos)
    elif q >= 2 and r <= -1 and s <= -3:
        ne.add(pos)
    elif q >= 2 and r >= 0 and s >= 3:
        se.add(pos)
    elif r >= 2 and q >= -2 and s >= 4:
        south.add(pos)
    elif q <= -2 and r >= 1 and s >= 3:
        sw.add(pos)
    elif q <= -2 and r <= 0 and s <= -3:
        nw.add(pos)
    else:
        # 未分配，手动处理
        pass

print(f'\n北: {len(north)}')
print(f'东北: {len(ne)}')
print(f'东南: {len(se)}')
print(f'南: {len(south)}')
print(f'西南: {len(sw)}')
print(f'西北: {len(nw)}')

# 检查未分配的
assigned = north | ne | se | south | sw | nw
unassigned = corners - assigned
print(f'\n未分配: {sorted(unassigned)}')

# 手动分配未分配的
# (-6,3): q=-6,r=3,s=-3 -> 西北
# (-3,-3): q=-3,r=-3,s=-6 -> 北
# (-3,6): q=-3,r=6,s=3 -> 西南
# (3,-6): q=3,r=-6,s=-3 -> 东北
# (3,3): q=3,r=3,s=6 -> 东南
# (6,-3): q=6,r=-3,s=3 -> 东北

nw.add((-6, 3))
north.add((-3, -3))
sw.add((-3, 6))
ne.add((3, -6))
se.add((3, 3))
ne.add((6, -3))

print('\n=== 最终分组 ===')
print(f'北: {len(north)} -> {sorted(north)}')
print(f'东北: {len(ne)} -> {sorted(ne)}')
print(f'东南: {len(se)} -> {sorted(se)}')
print(f'南: {len(south)} -> {sorted(south)}')
print(f'西南: {len(sw)} -> {sorted(sw)}')
print(f'西北: {len(nw)} -> {sorted(nw)}')

# 检查重叠
groups = [north, ne, se, south, sw, nw]
print('\n=== 检查重叠 ===')
for i in range(6):
    for j in range(i+1, 6):
        overlap = groups[i] & groups[j]
        if overlap:
            print(f'组{i}和组{j}重叠: {overlap}')

# 检查覆盖
all_assigned = set()
for g in groups:
    all_assigned |= g
print(f'\n覆盖: {len(all_assigned)}/{len(corners)}')
if len(all_assigned) == len(corners):
    print('完全覆盖！')
