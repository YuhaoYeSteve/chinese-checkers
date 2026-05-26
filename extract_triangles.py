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

# 6个尖端位置
tips = {
    (0, -5),   # 北
    (5, -5),   # 东北
    (5, 0),    # 东南
    (0, 5),    # 南
    (-5, 5),   # 西南
    (-5, 0),   # 西北
}

# 验证尖端是否在角位置中
for tip in tips:
    print(f'{tip} 在角位置中: {tip in corners}')

# 从每个尖端出发，使用BFS找到最近的9个位置，组成三角形
from collections import deque

def find_triangle(start, all_corners):
    """从起始位置出发，找到最近的9个位置（共10个）"""
    triangle = {start}
    queue = deque([(start, 0)])
    visited = {start}
    
    # 六边形方向
    directions = [(1,0),(1,-1),(0,-1),(-1,0),(-1,1),(0,1)]
    
    while queue and len(triangle) < 10:
        pos, dist = queue.popleft()
        for dq, dr in directions:
            neighbor = (pos[0] + dq, pos[1] + dr)
            if neighbor in all_corners and neighbor not in visited:
                visited.add(neighbor)
                triangle.add(neighbor)
                queue.append((neighbor, dist + 1))
                if len(triangle) >= 10:
                    break
    
    return triangle

# 为每个尖端找到三角形
triangles = []
for i, tip in enumerate(sorted(tips)):
    t = find_triangle(tip, corners)
    triangles.append(t)
    print(f'\n角{i} ({tip}): {len(t)} 个位置')
    print(f'  {sorted(t)}')

# 检查重叠
print('\n=== 检查重叠 ===')
for i in range(6):
    for j in range(i+1, 6):
        overlap = triangles[i] & triangles[j]
        if overlap:
            print(f'角{i}和角{j}重叠: {overlap}')

# 检查是否覆盖所有角位置
all_triangle_pos = set()
for t in triangles:
    all_triangle_pos |= t
print(f'\n三角形覆盖: {len(all_triangle_pos)}/{len(corners)}')
missing = corners - all_triangle_pos
if missing:
    print(f'缺失: {sorted(missing)}')
extra = all_triangle_pos - corners
if extra:
    print(f'多余: {sorted(extra)}')
