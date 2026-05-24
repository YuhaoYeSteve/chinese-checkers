"""
六角跳棋棋盘数据模型

使用轴向坐标系 (axial coordinates: q, r) 表示六边形网格。
棋盘为六角星形，共121个点位：中心六边形区域 + 6个角的三角形区域。

6个方向向量（顺时针）:
    方向0: ( 1,  0)  东
    方向1: ( 1, -1)  东北
    方向2: ( 0, -1)  西北
    方向3: (-1,  0)  西
    方向4: (-1,  1)  西南
    方向5: ( 0,  1)  东南
"""

from typing import Set, Tuple, List, Dict

# 轴向坐标: (q, r)
Position = Tuple[int, int]

# 六边形6个方向向量（顺时针）
DIRECTIONS = [
    (1, 0),   # 东
    (1, -1),  # 东北
    (0, -1),  # 西北
    (-1, 0),  # 西
    (-1, 1),  # 西南
    (0, 1),   # 东南
]


def _generate_hexagon(radius: int) -> Set[Position]:
    """生成半径为 radius 的六边形的所有坐标点（含边界）"""
    positions: Set[Position] = set()
    for q in range(-radius, radius + 1):
        r1 = max(-radius, -q - radius)
        r2 = min(radius, -q + radius)
        for r in range(r1, r2 + 1):
            positions.add((q, r))
    return positions


# 棋盘 = 半径6的六边形减去6个角的尖端
_HEX_RADIUS_6 = _generate_hexagon(6)
_CORNER_TIPS = {(0, -6), (6, -6), (6, 0), (0, 6), (-6, 6), (-6, 0)}

# 所有有效棋盘点位（121个）
ALL_BOARD_POSITIONS: Set[Position] = _HEX_RADIUS_6 - _CORNER_TIPS

# 6个角的三角形区域（每个10个棋子位）
# 北方三角形（角0: 北）
NORTH_TRIANGLE: Set[Position] = {
    (0, -5),           # 尖端
    (0, -4), (1, -4),  # 第2行
    (-1, -3), (0, -3), (1, -3),  # 第3行
    (-2, -2), (-1, -2), (0, -2), (1, -2),  # 第4行
}

# 南方三角形（角3: 南）
SOUTH_TRIANGLE: Set[Position] = {
    (0, 5),           # 尖端
    (-1, 4), (0, 4),  # 第2行
    (-1, 3), (0, 3), (1, 3),  # 第3行
    (-1, 2), (0, 2), (1, 2), (2, 2),  # 第4行
}

# 东北三角形（角1: 东北）
NORTH_EAST_TRIANGLE: Set[Position] = {
    (5, -5),           # 尖端
    (4, -4), (4, -3),  # 第2行
    (3, -3), (3, -2), (3, -1),  # 第3行
    (2, -2), (2, -1), (2, 0), (2, 1),  # 第4行
}

# 西南三角形（角4: 西南）
SOUTH_WEST_TRIANGLE: Set[Position] = {
    (-5, 5),           # 尖端
    (-4, 4), (-3, 4),  # 第2行
    (-3, 3), (-2, 3), (-1, 3),  # 第3行
    (-2, 2), (-1, 2), (0, 2), (1, 2),  # 第4行
}

# 东南三角形（角2: 东南）
SOUTH_EAST_TRIANGLE: Set[Position] = {
    (5, 0),           # 尖端
    (4, 0), (4, 1),   # 第2行
    (3, 1), (3, 2), (3, 3),  # 第3行
    (2, 2), (2, 3), (2, 4), (1, 4),  # 第4行
}

# 西北三角形（角5: 西北）
NORTH_WEST_TRIANGLE: Set[Position] = {
    (-5, 0),           # 尖端
    (-4, 0), (-4, -1),  # 第2行
    (-3, -1), (-3, -2), (-3, -3),  # 第3行
    (-2, -2), (-2, -3), (-2, -4), (-1, -4),  # 第4行
}

# 6个角的三角形区域（按角方向索引）
CORNER_TRIANGLES: List[Set[Position]] = [
    NORTH_TRIANGLE,      # 角0: 北
    NORTH_EAST_TRIANGLE, # 角1: 东北
    SOUTH_EAST_TRIANGLE, # 角2: 东南
    SOUTH_TRIANGLE,      # 角3: 南
    SOUTH_WEST_TRIANGLE, # 角4: 西南
    NORTH_WEST_TRIANGLE, # 角5: 西北
]


class Board:
    """
    六角跳棋棋盘类

    使用轴向坐标系 (q, r) 管理121个棋盘点位。
    棋盘结构：中心六边形区域 + 6个角的三角形区域。
    """

    # 所有有效棋盘点位（类级别缓存）
    _all_positions: Set[Position] = ALL_BOARD_POSITIONS

    def __init__(self):
        """初始化棋盘"""
        pass

    @property
    def all_positions(self) -> Set[Position]:
        """返回所有有效棋盘点位"""
        return Board._all_positions.copy()

    @property
    def position_count(self) -> int:
        """返回棋盘点位总数（应为121）"""
        return len(Board._all_positions)

    def is_valid_pos(self, pos: Position) -> bool:
        """
        检查坐标是否为有效棋盘点位

        Args:
            pos: 轴向坐标 (q, r)

        Returns:
            True 如果坐标在棋盘范围内
        """
        return pos in Board._all_positions

    def get_neighbors(self, pos: Position) -> List[Position]:
        """
        获取指定位置的所有相邻位置（6个方向）

        Args:
            pos: 轴向坐标 (q, r)

        Returns:
            相邻有效位置的列表
        """
        q, r = pos
        neighbors: List[Position] = []
        for dq, dr in DIRECTIONS:
            neighbor = (q + dq, r + dr)
            if self.is_valid_pos(neighbor):
                neighbors.append(neighbor)
        return neighbors

    def get_jump_destinations(self, pos: Position, occupied: Set[Position]) -> List[Position]:
        """
        获取从指定位置可以跳跃到达的所有位置

        跳跃规则：沿6个方向，如果相邻位置有棋子，且该方向再下一格为空位，则可以跳跃。

        Args:
            pos: 起始位置 (q, r)
            occupied: 当前被占据的位置集合

        Returns:
            可跳跃到达的位置列表
        """
        q, r = pos
        destinations: List[Position] = []
        for dq, dr in DIRECTIONS:
            # 相邻位置（需有棋子才能作为跳板）
            mid = (q + dq, r + dr)
            # 跳跃目标位置（需为空位且在棋盘内）
            dest = (q + 2 * dq, r + 2 * dr)
            if mid in occupied and self.is_valid_pos(dest) and dest not in occupied:
                destinations.append(dest)
        return destinations

    @staticmethod
    def get_start_positions(player_count: int, player_id: int) -> Set[Position]:
        """
        获取指定玩家的起始位置

        根据玩家数量和玩家ID，返回该玩家棋子初始放置的三角形区域。
        每个三角形区域有10个棋子位（标准六角跳棋）。

        Args:
            player_count: 玩家数量（2/3/4/6）
            player_id: 玩家ID（0起始）

        Returns:
            该玩家起始位置的坐标集合

        Raises:
            ValueError: 玩家数量不合法或玩家ID超出范围
        """
        if player_count not in (2, 3, 4, 6):
            raise ValueError(f"不支持 {player_count} 人对局，仅支持 2/3/4/6 人")
        if not (0 <= player_id < player_count):
            raise ValueError(f"玩家ID {player_id} 超出范围 [0, {player_count})")

        # 不同人数下的玩家角位分配
        layouts: Dict[int, List[int]] = {
            2: [0, 3],              # 北 vs 南（对角）
            3: [0, 2, 4],           # 北、东南、西南（间隔120度）
            4: [0, 1, 3, 4],        # 两对对角
            6: [0, 1, 2, 3, 4, 5],  # 所有角位
        }

        corner_index = layouts[player_count][player_id]
        return CORNER_TRIANGLES[corner_index].copy()

    @staticmethod
    def get_target_positions(player_count: int, player_id: int) -> Set[Position]:
        """
        获取指定玩家的目标位置（胜利区域）

        目标位置为对角玩家的起始位置。

        Args:
            player_count: 玩家数量（2/3/4/6）
            player_id: 玩家ID（0起始）

        Returns:
            该玩家目标位置的坐标集合

        Raises:
            ValueError: 玩家数量不合法或玩家ID超出范围
        """
        if player_count not in (2, 3, 4, 6):
            raise ValueError(f"不支持 {player_count} 人对局，仅支持 2/3/4/6 人")
        if not (0 <= player_id < player_count):
            raise ValueError(f"玩家ID {player_id} 超出范围 [0, {player_count})")

        layouts: Dict[int, List[int]] = {
            2: [0, 3],
            3: [0, 2, 4],
            4: [0, 1, 3, 4],
            6: [0, 1, 2, 3, 4, 5],
        }

        corner_index = layouts[player_count][player_id]
        # 目标位置为对角（+3 mod 6）
        target_corner = (corner_index + 3) % 6
        return CORNER_TRIANGLES[target_corner].copy()

    def get_distance(self, pos1: Position, pos2: Position) -> int:
        """
        计算两个位置之间的六边形距离

        使用轴向坐标的距离公式：
        distance = (|q1 - q2| + |r1 - r2| + |(q1 + r1) - (q2 + r2)|) / 2

        Args:
            pos1: 位置1 (q, r)
            pos2: 位置2 (q, r)

        Returns:
            两个位置之间的六边形距离
        """
        q1, r1 = pos1
        q2, r2 = pos2
        return (abs(q1 - q2) + abs(r1 - r2) + abs((q1 + r1) - (q2 + r2))) // 2

    def __repr__(self) -> str:
        return f"Board(positions={self.position_count})"

    def __contains__(self, pos: Position) -> bool:
        """支持 `pos in board` 语法"""
        return self.is_valid_pos(pos)
