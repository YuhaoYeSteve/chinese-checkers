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

# 六边形距离
def hex_dist(a, b):
    return (abs(a[0]-b[0]) + abs(a[1]-b[1]) + abs((a[0]+a[1])-(b[0]+b[1]))) // 2

# 6个尖端
tips = [
    (0, -5),   # 北
    (5, -5),   # 东北
    (5, 0),    # 东南
    (0, 5),    # 南
    (-5, 5),   # 西南
    (-5, 0),   # 西北
]

# 方法：对每个角位置，计算到6个尖端的距离
# 然后基于距离和坐标特征进行分组

# 首先，基于到最近尖端的距离进行初步分组
assignment = {i: [] for i in range(6)}
for pos in corners:
    dists = [(hex_dist(pos, tip), i) for i, tip in enumerate(tips)]
    dists.sort()
    # 记录最近距离和次近距离
    min_dist, min_i = dists[0]
    second_dist, second_i = dists[1] if len(dists) > 1 else (999, -1)
    
    # 如果最近距离明显小于次近距离，直接分配
    if second_dist - min_dist >= 1:
        assignment[min_i].append((pos, min_dist))
    else:
        # 距离相近，需要进一步判断
        # 暂时不分配
        pass

# 打印初步分配结果
print('=== 初步分配 ===')
for i in range(6):
    print(f'角{i}: {len(assignment[i])} 个')

# 找出未分配的
assigned_pos = set()
for items in assignment.values():
    for pos, _ in items:
        assigned_pos.add(pos)
unassigned = corners - assigned_pos
print(f'\n未分配: {len(unassigned)} 个')
for pos in sorted(unassigned):
    dists = sorted([(hex_dist(pos, tip), i) for i, tip in enumerate(tips)])
    print(f'  {pos}: {dists[:3]}')

# 手动分配未分配的
# 基于坐标特征判断
for pos in unassigned:
    q, r = pos
    s = q + r
    
    # 判断属于哪个角
    if r <= -3 and s <= -5:
        assignment[0].append((pos, hex_dist(pos, tips[0])))
    elif q >= 3 and r <= -3:
        assignment[1].append((pos, hex_dist(pos, tips[1])))
    elif q >= 3 and r >= 0:
        assignment[2].append((pos, hex_dist(pos, tips[2])))
    elif r >= 3 and s >= 5:
        assignment[3].append((pos, hex_dist(pos, tips[3])))
    elif q <= -3 and r >= 3:
        assignment[4].append((pos, hex_dist(pos, tips[4])))
    elif q <= -3 and r <= 0:
        assignment[5].append((pos, hex_dist(pos, tips[5])))
    else:
        # 特殊情况
        print(f'仍然未分配: {pos}')

# 打印最终分配结果
print('\n=== 最终分配 ===')
final_groups = []
for i in range(6):
    group = set(pos for pos, _ in assignment[i])
    final_groups.append(group)
    print(f'角{i} ({tips[i]}): {len(group)} 个')
    print(f'  {sorted(group)}')

# 检查重叠
print('\n=== 检查重叠 ===')
for i in range(6):
    for j in range(i+1, 6):
        overlap = final_groups[i] & final_groups[j]
        if overlap:
            print(f'角{i}和角{j}重叠: {overlap}')

# 检查覆盖
all_assigned = set()
for g in final_groups:
    all_assigned |= g
print(f'\n覆盖: {len(all_assigned)}/{len(corners)}')
if len(all_assigned) == len(corners):
    print('完全覆盖！')
    
    # 输出Python代码格式的三角形定义
    print('\n=== Python代码 ===')
    names = ['NORTH_TRIANGLE', 'NORTH_EAST_TRIANGLE', 'SOUTH_EAST_TRIANGLE',
             'SOUTH_TRIANGLE', 'SOUTH_WEST_TRIANGLE', 'NORTH_WEST_TRIANGLE']
    for i in range(6):
        print(f'{names[i]} = {{')
        for pos in sorted(final_groups[i]):
            print(f'    {pos},')
        print('}')
