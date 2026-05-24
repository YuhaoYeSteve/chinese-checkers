"""
六角跳棋规则引擎

负责：
- 单步移动合法性检查
- 跳跃移动检测（含连续跳跃，BFS）
- 所有可达位置计算
- 移动合法性综合判断
"""

from typing import Set, Tuple, List, Dict
from .board import Board, DIRECTIONS, Position


class Rules:
    """
    跳棋规则引擎

    基于 Board 提供走法规则判断。
    """

    def __init__(self, board: Board):
        """
        初始化规则引擎

        Args:
            board: 棋盘实例
        """
        self._board = board

    @property
    def board(self) -> Board:
        """关联的棋盘实例"""
        return self._board

    def get_single_step_moves(self, pos: Position, occupied: Set[Position]) -> List[Position]:
        """
        获取从指定位置可以单步移动到的所有位置

        单步移动：移动到相邻的6个方向中的空位。

        Args:
            pos: 起始位置
            occupied: 当前被占据的位置集合

        Returns:
            可单步移动到达的位置列表
        """
        neighbors = self._board.get_neighbors(pos)
        return [n for n in neighbors if n not in occupied]

    def get_jump_moves(self, pos: Position, occupied: Set[Position]) -> List[Position]:
        """
        获取从指定位置可以一步跳跃到达的所有位置

        跳跃规则：沿6个方向，相邻位置有棋子，再下一格为空位且在棋盘内。

        Args:
            pos: 起始位置
            occupied: 当前被占据的位置集合

        Returns:
            可一步跳跃到达的位置列表
        """
        return self._board.get_jump_destinations(pos, occupied)

    def get_all_reachable(self, pos: Position, occupied: Set[Position]) -> Set[Position]:
        """
        使用BFS获取从指定位置可以到达的所有位置（含连续跳跃）

        注意：起始位置本身不在返回结果中。

        Args:
            pos: 起始位置
            occupied: 当前被占据的位置集合（起始位置不应在occupied中）

        Returns:
            所有可达位置集合
        """
        reachable: Set[Position] = set()
        # BFS队列，存储通过跳跃到达的位置
        queue: List[Position] = [pos]
        visited: Set[Position] = {pos}

        while queue:
            current = queue.pop(0)
            # 获取从current可以跳跃到达的位置
            jumps = self._board.get_jump_destinations(current, occupied)
            for dest in jumps:
                if dest not in visited:
                    visited.add(dest)
                    reachable.add(dest)
                    queue.append(dest)

        return reachable

    def get_all_valid_moves(self, pos: Position, occupied: Set[Position]) -> Set[Position]:
        """
        获取从指定位置的所有合法移动位置（单步 + 跳跃/连跳）

        规则：如果存在跳跃/连跳可达的位置，则只能跳跃（不能单步）。
              如果没有跳跃可达的位置，则可以单步移动。

        Args:
            pos: 起始位置
            occupied: 当前被占据的位置集合

        Returns:
            所有合法目标位置集合
        """
        jump_reachable = self.get_all_reachable(pos, occupied)
        if jump_reachable:
            return jump_reachable
        # 没有跳跃可走时，可以单步移动
        return set(self.get_single_step_moves(pos, occupied))

    def is_valid_move(self, from_pos: Position, to_pos: Position, occupied: Set[Position]) -> bool:
        """
        判断从 from_pos 到 to_pos 是否为合法移动

        Args:
            from_pos: 起始位置
            to_pos: 目标位置
            occupied: 当前被占据的位置集合

        Returns:
            True 如果移动合法
        """
        if to_pos in occupied:
            return False
        if not self._board.is_valid_pos(to_pos):
            return False

        valid_moves = self.get_all_valid_moves(from_pos, occupied)
        return to_pos in valid_moves

    def has_any_valid_move(self, pos: Position, occupied: Set[Position]) -> bool:
        """
        判断指定位置是否有任何合法移动

        Args:
            pos: 起始位置
            occupied: 当前被占据的位置集合

        Returns:
            True 如果存在合法移动
        """
        return len(self.get_all_valid_moves(pos, occupied)) > 0
