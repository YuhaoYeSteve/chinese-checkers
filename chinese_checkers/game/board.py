from typing import List, Tuple, Set, Dict, Optional

Position = Tuple[int, int]

# 六边形6个方向向量
DIRECTIONS = [
    (1, 0),    # 东
    (1, -1),   # 东北
    (0, -1),   # 西北
    (-1, 0),   # 西
    (-1, 1),   # 西南
    (0, 1),    # 东南
]


# 手动定义标准六角跳棋棋盘的121个点位
# 基于标准六角跳棋棋盘布局
_hex_center = {(q, r) for q in range(-4, 5) for r in range(-4, 5) if -4 <= -q-r <= 4}

_north_extra = {
    (0, -5), (1, -5), (2, -5), (3, -5),
    (0, -6), (1, -6), (2, -6),
    (0, -7), (1, -7),
    (0, -8),
}

_south_extra = {
    (0, 5), (-1, 5), (-2, 5), (-3, 5),
    (0, 6), (-1, 6), (-2, 6),
    (0, 7), (-1, 7),
    (0, 8),
}

_ne_extra = {
    (5, -4), (5, -3), (5, -2), (5, -1),
    (6, -4), (6, -3), (6, -2),
    (7, -4), (7, -3),
    (8, -4),
}

_sw_extra = {
    (-5, 4), (-5, 3), (-5, 2), (-5, 1),
    (-6, 4), (-6, 3), (-6, 2),
    (-7, 4), (-7, 3),
    (-8, 4),
}

_se_extra = {
    (5, 0), (5, 1), (5, 2), (5, 3),
    (6, 0), (6, 1), (6, 2),
    (7, 0), (7, 1),
    (8, 0),
}

_nw_extra = {
    (-5, 0), (-5, -1), (-5, -2), (-5, -3),
    (-6, 0), (-6, -1), (-6, -2),
    (-7, 0), (-7, -1),
    (-8, 0),
}

ALL_BOARD_POSITIONS = _hex_center | _north_extra | _south_extra | _ne_extra | _sw_extra | _se_extra | _nw_extra


def _generate_triangle(tip: Position, direction1: Position, direction2: Position, size: int = 4) -> List[Position]:
    """生成三角形区域的点位"""
    positions = []
    for row in range(size):
        for col in range(row + 1):
            q = tip[0] + row * direction1[0] + col * direction2[0]
            r = tip[1] + row * direction1[1] + col * direction2[1]
            positions.append((q, r))
    return positions


# 定义6个角的三角形
NORTH_TRIANGLE = _generate_triangle((0, -4), (0, 1), (1, 0))
SOUTH_TRIANGLE = _generate_triangle((0, 4), (0, -1), (-1, 0))
NORTH_EAST_TRIANGLE = _generate_triangle((4, -4), (-1, 0), (-1, 1))
SOUTH_WEST_TRIANGLE = _generate_triangle((-4, 4), (1, 0), (1, -1))
SOUTH_EAST_TRIANGLE = _generate_triangle((4, 0), (-1, 0), (0, -1))
NORTH_WEST_TRIANGLE = _generate_triangle((-4, 0), (1, 0), (0, 1))

CORNER_TRIANGLES = [
    NORTH_TRIANGLE,      # 0 - 北
    NORTH_EAST_TRIANGLE, # 1 - 东北
    SOUTH_EAST_TRIANGLE, # 2 - 东南
    SOUTH_TRIANGLE,      # 3 - 南
    SOUTH_WEST_TRIANGLE, # 4 - 西南
    NORTH_WEST_TRIANGLE, # 5 - 西北
]


class Board:
    def __init__(self):
        self.positions = ALL_BOARD_POSITIONS
        self.corner_triangles = CORNER_TRIANGLES

    def is_valid_pos(self, pos: Position) -> bool:
        return pos in self.positions

    def get_neighbors(self, pos: Position) -> List[Position]:
        q, r = pos
        neighbors = []
        for dq, dr in DIRECTIONS:
            nq, nr = q + dq, r + dr
            if self.is_valid_pos((nq, nr)):
                neighbors.append((nq, nr))
        return neighbors

    def get_jump_destinations(self, pos: Position, occupied: Set[Position]) -> List[Position]:
        q, r = pos
        destinations = []
        for dq, dr in DIRECTIONS:
            mid_q, mid_r = q + dq, r + dr
            dest_q, dest_r = q + 2 * dq, r + 2 * dr
            if (mid_q, mid_r) in occupied and self.is_valid_pos((dest_q, dest_r)) and (dest_q, dest_r) not in occupied:
                destinations.append((dest_q, dest_r))
        return destinations

    def get_all_reachable_by_jump(self, pos: Position, occupied: Set[Position]) -> Set[Position]:
        visited = set()
        queue = [pos]
        while queue:
            current = queue.pop(0)
            if current in visited:
                continue
            visited.add(current)
            for dest in self.get_jump_destinations(current, occupied):
                if dest not in visited:
                    queue.append(dest)
        visited.remove(pos)
        return visited

    def get_start_positions(self, player_count: int, player_id: int) -> List[Position]:
        if player_count == 2:
            mapping = {0: 0, 1: 3}
        elif player_count == 3:
            mapping = {0: 0, 1: 2, 2: 4}
        elif player_count == 4:
            mapping = {0: 0, 1: 1, 2: 3, 3: 4}
        elif player_count == 6:
            mapping = {i: i for i in range(6)}
        else:
            raise ValueError(f"Unsupported player count: {player_count}")
        corner_idx = mapping[player_id]
        return self.corner_triangles[corner_idx][:]

    def get_target_positions(self, player_count: int, player_id: int) -> List[Position]:
        if player_count == 2:
            mapping = {0: 3, 1: 0}
        elif player_count == 3:
            mapping = {0: 3, 1: 5, 2: 1}
        elif player_count == 4:
            mapping = {0: 3, 1: 4, 2: 0, 3: 1}
        elif player_count == 6:
            mapping = {0: 3, 1: 4, 2: 5, 3: 0, 4: 1, 5: 2}
        else:
            raise ValueError(f"Unsupported player count: {player_count}")
        corner_idx = mapping[player_id]
        return self.corner_triangles[corner_idx][:]

    def get_distance(self, pos1: Position, pos2: Position) -> int:
        q1, r1 = pos1
        q2, r2 = pos2
        return (abs(q1 - q2) + abs(r1 - r2) + abs(q1 + r1 - q2 - r2)) // 2

    def __contains__(self, pos: Position) -> bool:
        return self.is_valid_pos(pos)

    @property
    def all_positions(self) -> Set[Position]:
        return self.positions.copy()

    @property
    def position_count(self) -> int:
        return len(self.positions)
