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

# 6个尖端
tips = [
    (0, -5),   # 北
    (5, -5),   # 东北
    (5, 0),    # 东南
    (0, 5),    # 南
    (-5, 5),   # 西南
    (-5, 0),   # 西北
]

# 六边形距离
def hex_dist(a, b):
    return (abs(a[0]-b[0]) + abs(a[1]-b[1]) + abs((a[0]+a[1])-(b[0]+b[1]))) // 2

# 为每个角找到10个位置
def find_triangle_for_tip(tip, corners, exclude):
    """为指定尖端找到10个最近的角位置"""
    candidates = []
    for pos in corners:
        if pos not in exclude:
            candidates.append((hex_dist(pos, tip), pos))
    candidates.sort()
    return [pos for _, pos in candidates[:10]]

# 依次分配，避免重叠
assigned = set()
triangles = []

for i, tip in enumerate(tips):
    triangle = find_triangle_for_tip(tip, corners, assigned)
    triangles.append(set(triangle))
    assigned |= set(triangle)
    print(f'角{i} ({tip}): {len(triangle)} 个')
    print(f'  {sorted(triangle)}')

# 检查
print(f'\n覆盖: {len(assigned)}/{len(corners)}')

# 输出Python代码
print('\n=== Python代码 ===')
names = ['NORTH_TRIANGLE', 'NORTH_EAST_TRIANGLE', 'SOUTH_EAST_TRIANGLE',
         'SOUTH_TRIANGLE', 'SOUTH_WEST_TRIANGLE', 'NORTH_WEST_TRIANGLE']
for i in range(6):
    print(f'{names[i]} = {{')
    for pos in sorted(triangles[i]):
        print(f'    {pos},')
    print('}')
