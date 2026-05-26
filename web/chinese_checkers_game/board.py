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

Position = tuple

DIRECTIONS = [
    (1, 0),
    (1, -1),
    (0, -1),
    (-1, 0),
    (-1, 1),
    (0, 1),
]

ALL_BOARD_POSITIONS = {
    (0, 0),
    (1, 0), (1, -1), (0, -1), (-1, 0), (-1, 1), (0, 1),
    (2, 0), (2, -1), (2, -2), (1, -2), (0, -2), (-1, -1),
    (-2, 0), (-2, 1), (-2, 2), (-1, 2), (0, 2), (1, 1),
    (3, 0), (3, -1), (3, -2), (3, -3), (2, -3), (1, -3),
    (0, -3), (-1, -2), (-2, -1), (-3, 0), (-3, 1), (-3, 2),
    (-3, 3), (-2, 3), (-1, 3), (0, 3), (1, 2), (2, 1),
    (4, 0), (4, -1), (4, -2), (4, -3), (4, -4), (3, -4),
    (2, -4), (1, -4), (0, -4), (-1, -3), (-2, -2), (-3, -1),
    (-4, 0), (-4, 1), (-4, 2), (-4, 3), (-4, 4), (-3, 4),
    (-2, 4), (-1, 4), (0, 4), (1, 3), (2, 2), (3, 1),
    (0, -8),
    (0, -7), (1, -7),
    (0, -6), (1, -6), (2, -6),
    (0, -5), (1, -5), (2, -5), (3, -5),
    (-8, 0),
    (-7, 0), (-6, -1),
    (-6, 0), (-5, -1), (-4, -2),
    (-5, 0), (-4, -1), (-3, -2), (-2, -3),
    (-8, 8),
    (-7, 7), (-7, 6),
    (-6, 6), (-6, 5), (-6, 4),
    (-5, 5), (-5, 4), (-5, 3), (-5, 2),
    (0, 8),
    (-1, 7), (0, 7),
    (-2, 6), (-1, 6), (0, 6),
    (-3, 5), (-2, 5), (-1, 5), (0, 5),
    (8, 0),
    (7, 0), (6, 1),
    (6, 0), (5, 1), (4, 2),
    (5, 0), (4, 1), (3, 2), (2, 3),
    (8, -8),
    (7, -7), (7, -6),
    (6, -6), (6, -5), (6, -4),
    (5, -5), (5, -4), (5, -3), (5, -2),
}

NORTH_TRIANGLE = {
    (0, -8),
    (0, -7), (1, -7),
    (0, -6), (1, -6), (2, -6),
    (0, -5), (1, -5), (2, -5), (3, -5),
}

NORTH_EAST_TRIANGLE = {
    (-8, 0),
    (-7, 0), (-6, -1),
    (-6, 0), (-5, -1), (-4, -2),
    (-5, 0), (-4, -1), (-3, -2), (-2, -3),
}

SOUTH_EAST_TRIANGLE = {
    (-8, 8),
    (-7, 7), (-7, 6),
    (-6, 6), (-6, 5), (-6, 4),
    (-5, 5), (-5, 4), (-5, 3), (-5, 2),
}

SOUTH_TRIANGLE = {
    (0, 8),
    (-1, 7), (0, 7),
    (-2, 6), (-1, 6), (0, 6),
    (-3, 5), (-2, 5), (-1, 5), (0, 5),
}

SOUTH_WEST_TRIANGLE = {
    (8, 0),
    (7, 0), (6, 1),
    (6, 0), (5, 1), (4, 2),
    (5, 0), (4, 1), (3, 2), (2, 3),
}

NORTH_WEST_TRIANGLE = {
    (8, -8),
    (7, -7), (7, -6),
    (6, -6), (6, -5), (6, -4),
    (5, -5), (5, -4), (5, -3), (5, -2),
}

CORNER_TRIANGLES = [
    NORTH_TRIANGLE,
    NORTH_EAST_TRIANGLE,
    SOUTH_EAST_TRIANGLE,
    SOUTH_TRIANGLE,
    SOUTH_WEST_TRIANGLE,
    NORTH_WEST_TRIANGLE,
]


class Board:
    """
    六角跳棋棋盘类

    使用轴向坐标系 (q, r) 管理121个棋盘点位。
    棋盘结构：中心六边形区域 + 6个角的三角形区域。
    """

    _all_positions = ALL_BOARD_POSITIONS

    def __init__(self):
        pass

    @property
    def all_positions(self):
        """返回所有有效棋盘点位"""
        return Board._all_positions.copy()

    @property
    def position_count(self):
        """返回棋盘点位总数（应为121）"""
        return len(Board._all_positions)

    def is_valid_pos(self, pos):
        """
        检查坐标是否为有效棋盘点位

        Args:
            pos: 轴向坐标 (q, r)

        Returns:
            True 如果坐标在棋盘范围内
        """
        return pos in Board._all_positions

    def get_neighbors(self, pos):
        """
        获取指定位置的所有相邻位置（6个方向）

        Args:
            pos: 轴向坐标 (q, r)

        Returns:
            相邻有效位置的列表
        """
        q, r = pos
        neighbors = []
        for dq, dr in DIRECTIONS:
            neighbor = (q + dq, r + dr)
            if self.is_valid_pos(neighbor):
                neighbors.append(neighbor)
        return neighbors

    def get_jump_destinations(self, pos, occupied):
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
        destinations = []
        for dq, dr in DIRECTIONS:
            mid = (q + dq, r + dr)
            dest = (q + 2 * dq, r + 2 * dr)
            if mid in occupied and self.is_valid_pos(dest) and dest not in occupied:
                destinations.append(dest)
        return destinations

    @staticmethod
    def get_start_positions(player_count, player_id):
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

        layouts = {
            2: [0, 3],
            3: [0, 2, 4],
            4: [0, 1, 3, 4],
            6: [0, 1, 2, 3, 4, 5],
        }

        corner_index = layouts[player_count][player_id]
        return CORNER_TRIANGLES[corner_index].copy()

    @staticmethod
    def get_target_positions(player_count, player_id):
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

        layouts = {
            2: [0, 3],
            3: [0, 2, 4],
            4: [0, 1, 3, 4],
            6: [0, 1, 2, 3, 4, 5],
        }

        corner_index = layouts[player_count][player_id]
        target_corner = (corner_index + 3) % 6
        return CORNER_TRIANGLES[target_corner].copy()

    def get_distance(self, pos1, pos2):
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

    def __repr__(self):
        return f"Board(positions={self.position_count})"

    def __contains__(self, pos):
        """支持 `pos in board` 语法"""
        return self.is_valid_pos(pos)
