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

# 基于坐标范围严格分组
# 每个角的位置应该满足特定的坐标条件

def classify_corner(pos):
    """根据坐标判断位置属于哪个角"""
    q, r = pos
    s = q + r
    
    # 北角: r <= -2, 且 q 在 [-3, 2] 范围内（大致）
    # 更精确: 北角的位置应该满足 r <= -2 且 s <= -3
    if r <= -2 and s <= -3 and q <= 2:
        return 0
    
    # 东北角: q >= 2, r <= -1, s <= -2
    if q >= 2 and r <= -1 and s <= -2:
        return 1
    
    # 东南角: q >= 2, r >= 0, s >= 2
    if q >= 2 and r >= 0 and s >= 2:
        return 2
    
    # 南角: r >= 2, s >= 3, q >= -3
    if r >= 2 and s >= 3 and q >= -3:
        return 3
    
    # 西南角: q <= -2, r >= 1, s >= 2
    if q <= -2 and r >= 1 and s >= 2:
        return 4
    
    # 西北角: q <= -2, r <= 0, s <= -2
    if q <= -2 and r <= 0 and s <= -2:
        return 5
    
    return None

# 分类
groups = {i: set() for i in range(6)}
unclassified = set()

for pos in corners:
    corner = classify_corner(pos)
    if corner is not None:
        groups[corner].add(pos)
    else:
        unclassified.add(pos)

print(f'\n初步分类:')
for i in range(6):
    print(f'角{i}: {len(groups[i])} 个')

print(f'\n未分类: {len(unclassified)} 个')
for pos in sorted(unclassified):
    q, r = pos
    s = q + r
    print(f'  {pos}: q={q}, r={r}, s={s}')

# 手动分配未分类的
# 根据坐标特征判断
for pos in list(unclassified):
    q, r = pos
    s = q + r
    
    # 根据最近的角来分配
    if s <= -4:
        if q >= 0:
            groups[1].add(pos)  # 东北
        else:
            groups[0].add(pos)  # 北
    elif s >= 4:
        if q >= 0:
            groups[2].add(pos)  # 东南
        else:
            groups[3].add(pos)  # 南
    elif q >= 3:
        if r <= 0:
            groups[1].add(pos)  # 东北
        else:
            groups[2].add(pos)  # 东南
    elif q <= -3:
        if r >= 0:
            groups[4].add(pos)  # 西南
        else:
            groups[5].add(pos)  # 西北
    else:
        # 根据到各尖端的距离
        tips = [(0, -5), (5, -5), (5, 0), (0, 5), (-5, 5), (-5, 0)]
        def dist(a, b):
            return (abs(a[0]-b[0]) + abs(a[1]-b[1]) + abs((a[0]+a[1])-(b[0]+b[1]))) // 2
        dists = [(dist(pos, tip), i) for i, tip in enumerate(tips)]
        dists.sort()
        groups[dists[0][1]].add(pos)

print(f'\n=== 最终分类 ===')
names = ['北', '东北', '东南', '南', '西南', '西北']
for i in range(6):
    print(f'角{i} ({names[i]}): {len(groups[i])} 个')
    print(f'  {sorted(groups[i])}')

# 检查重叠
print(f'\n=== 检查重叠 ===')
for i in range(6):
    for j in range(i+1, 6):
        overlap = groups[i] & groups[j]
        if overlap:
            print(f'角{i}和角{j}重叠: {overlap}')

# 检查覆盖
all_assigned = set()
for g in groups.values():
    all_assigned |= g
print(f'\n覆盖: {len(all_assigned)}/{len(corners)}')

# 输出Python代码
if len(all_assigned) == len(corners):
    print('\n=== Python代码 ===')
    code_names = ['NORTH_TRIANGLE', 'NORTH_EAST_TRIANGLE', 'SOUTH_EAST_TRIANGLE',
                  'SOUTH_TRIANGLE', 'SOUTH_WEST_TRIANGLE', 'NORTH_WEST_TRIANGLE']
    for i in range(6):
        print(f'{code_names[i]} = {{')
        for pos in sorted(groups[i]):
            print(f'    {pos},')
        print('}')
