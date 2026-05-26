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

# 六边形距离函数
def hex_distance(a, b):
    return (abs(a[0]-b[0]) + abs(a[1]-b[1]) + abs((a[0]+a[1])-(b[0]+b[1]))) // 2

# 6个尖端位置
tips = [
    (0, -5),   # 北 (角0)
    (5, -5),   # 东北 (角1)
    (5, 0),    # 东南 (角2)
    (0, 5),    # 南 (角3)
    (-5, 5),   # 西南 (角4)
    (-5, 0),   # 西北 (角5)
]

# 方法：每个角位置分配给最近的尖端
# 如果距离相同，则需要特殊处理

# 先计算每个角位置到各个尖端的距离
distances = {}
for pos in corners:
    dists = [(hex_distance(pos, tip), i) for i, tip in enumerate(tips)]
    dists.sort()
    distances[pos] = dists

# 分配位置给最近的尖端
assignment = {i: set() for i in range(6)}
for pos, dists in distances.items():
    # 找到最小距离
    min_dist = dists[0][0]
    # 找到所有具有最小距离的尖端
    closest = [i for d, i in dists if d == min_dist]
    if len(closest) == 1:
        assignment[closest[0]].add(pos)
    else:
        # 距离相同，暂时不分配
        pass

# 检查分配结果
for i in range(6):
    print(f'角{i} ({tips[i]}): {len(assignment[i])} 个位置')

# 找出未分配的位置
assigned = set()
for s in assignment.values():
    assigned |= s
unassigned = corners - assigned
print(f'\n未分配: {len(unassigned)} 个')
for pos in sorted(unassigned):
    dists = distances[pos]
    print(f'  {pos}: {dists}')

# 手动分配未分配的位置
# 这些位置通常位于两个角的边界上
# 根据几何结构手动分配

# 重新尝试：使用更严格的条件
# 每个角的位置不仅距离尖端最近，还要满足方向条件

# 定义每个角的"方向锥"
# 角0 (北): r <= -2, 且 |q| <= |r+5| (大致)
# 让我用更简单的方法：基于象限

def get_corner_by_quadrant(pos):
    q, r = pos
    s = q + r
    
    # 北角: r <= -2, q 接近 0
    if r <= -2 and abs(q) <= abs(r) - 2:
        return 0
    # 东北角: q >= 2, s <= -2
    elif q >= 2 and s <= -2:
        return 1
    # 东南角: q >= 2, s >= 2
    elif q >= 2 and s >= 2:
        return 2
    # 南角: r >= 2, abs(q) <= r - 2
    elif r >= 2 and abs(q) <= r - 2:
        return 3
    # 西南角: q <= -2, s >= 2
    elif q <= -2 and s >= 2:
        return 4
    # 西北角: q <= -2, s <= -2
    elif q <= -2 and s <= -2:
        return 5
    else:
        return None

# 使用象限方法分配
assignment2 = {i: set() for i in range(6)}
for pos in corners:
    corner = get_corner_by_quadrant(pos)
    if corner is not None:
        assignment2[corner].add(pos)
    else:
        print(f'未分配: {pos}')

print('\n=== 象限分配结果 ===')
for i in range(6):
    print(f'角{i}: {len(assignment2[i])} 个位置')
    print(f'  {sorted(assignment2[i])}')

# 检查重叠
print('\n=== 检查重叠 ===')
for i in range(6):
    for j in range(i+1, 6):
        overlap = assignment2[i] & assignment2[j]
        if overlap:
            print(f'角{i}和角{j}重叠: {overlap}')

# 检查覆盖
all_assigned = set()
for s in assignment2.values():
    all_assigned |= s
print(f'\n覆盖: {len(all_assigned)}/{len(corners)}')
