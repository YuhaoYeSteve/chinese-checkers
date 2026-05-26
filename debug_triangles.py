import sys, os
project_root = os.path.dirname(os.path.abspath(__file__))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from chinese_checkers.game.board import (
    CORNER_TRIANGLES, ALL_BOARD_POSITIONS, _generate_hexagon
)

# 计算角位置
center = _generate_hexagon(4)
corner_positions = ALL_BOARD_POSITIONS - center
print(f'角位置总数: {len(corner_positions)}')

# 检查每个三角形
for i, tri in enumerate(CORNER_TRIANGLES):
    print(f'角{i}: {len(tri)}个位置')
    invalid = [p for p in tri if p not in ALL_BOARD_POSITIONS]
    if invalid:
        print(f'  无效位置: {invalid}')

# 检查重叠
all_positions = set()
overlaps = 0
for i, tri in enumerate(CORNER_TRIANGLES):
    for p in tri:
        if p in all_positions:
            overlaps += 1
            print(f'重叠: {p} 在角{i}')
        all_positions.add(p)

print(f'总唯一位置: {len(all_positions)}')
print(f'重叠数: {overlaps}')
print(f'遗漏位置: {len(corner_positions - all_positions)}')
if corner_positions - all_positions:
    print(f'遗漏: {sorted(corner_positions - all_positions)}')
