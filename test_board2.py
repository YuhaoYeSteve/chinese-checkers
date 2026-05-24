# 验证正确的棋盘大小

# 标准六角跳棋棋盘 = 中心六边形(r=4) + 6个三角形
# 中心六边形有 1 + 6 + 12 + 18 + 24 = 61 个点
# 6个三角形各10个点，但它们与六边形共享底边
# 所以总点数 = 61 + 6*(10-4) = 61 + 36 = 97? 
# 不对，让我重新算

# 实际上标准六角跳棋棋盘是121个点位
# 让我用另一种方式生成

positions = set()

# 中心六边形 (半径4)
for q in range(-4, 5):
    for r in range(-4, 5):
        s = -q - r
        if -4 <= s <= 4:
            positions.add((q, r))

print('Center hexagon:', len(positions))

# 6个三角形是在六边形外面延伸出去的
# 北三角形: 尖端在 (0, -4), 向 r 负方向延伸
# 但 (0, -4) 已经在六边形内了
# 三角形的其他点：
# row 0: (0, -4) - 已在六边形
# row 1: (0, -5), (1, -5) - 新点
# row 2: (0, -6), (1, -6), (2, -6) - 新点
# row 3: (0, -7), (1, -7), (2, -7), (3, -7) - 新点

# 北三角形
for row in range(1, 5):
    for col in range(row + 1):
        q = col
        r = -4 - row
        positions.add((q, r))

# 南三角形
for row in range(1, 5):
    for col in range(row + 1):
        q = -col
        r = 4 + row
        positions.add((q, r))

print('After N/S triangles:', len(positions))

# 东北三角形: 尖端在 (4, -4)
for row in range(1, 5):
    for col in range(row + 1):
        q = 4 + row
        r = -4 + col
        positions.add((q, r))

# 西南三角形: 尖端在 (-4, 4)
for row in range(1, 5):
    for col in range(row + 1):
        q = -4 - row
        r = 4 - col
        positions.add((q, r))

print('After NE/SW triangles:', len(positions))

# 东南三角形: 尖端在 (4, 0)
for row in range(1, 5):
    for col in range(row + 1):
        q = 4 + col
        r = row
        positions.add((q, r))

# 西北三角形: 尖端在 (-4, 0)
for row in range(1, 5):
    for col in range(row + 1):
        q = -4 - col
        r = -row
        positions.add((q, r))

print('Total positions:', len(positions))
print('Expected: 121')

# 验证各三角形
from chinese_checkers.game.board import CORNER_TRIANGLES

for i, tri in enumerate(CORNER_TRIANGLES):
    valid = [p for p in tri if p in positions]
    print(f'Triangle {i}: {len(tri)} defined, {len(valid)} valid')
