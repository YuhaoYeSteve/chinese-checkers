#!/usr/bin/env python3
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from chinese_checkers.game import Board, Piece, Player, PLAYER_COLORS
from chinese_checkers.game.rules import Rules


def test_single_step_moves():
    print("=== 单步移动测试 ===")
    board = Board()
    rules = Rules(board)
    # 中心点(0,0)的6个邻居都为空时应可移动
    moves = rules.get_single_step_moves((0, 0), set())
    assert len(moves) == 6, f"中心点应有6个单步移动，实际{len(moves)}"
    # 如果邻居被占据，则不能移动到那里
    occupied = {(1, 0)}
    moves = rules.get_single_step_moves((0, 0), occupied)
    assert (1, 0) not in moves
    print("单步移动测试通过")


def test_jump_moves():
    print("=== 跳跃移动测试 ===")
    board = Board()
    rules = Rules(board)
    # (0,0) -> (0,1)有棋子 -> 可跳到(0,2)
    occupied = {(0, 1)}
    jumps = rules.get_jump_moves((0, 0), occupied)
    assert (0, 2) in jumps, f"应能跳到(0,2)，实际{jumps}"
    print("跳跃移动测试通过")


def test_all_reachable_with_chained_jumps():
    print("=== 连续跳跃测试 ===")
    board = Board()
    rules = Rules(board)
    # 设置一个可以连跳的场景
    # (0,0) -> (0,1)有棋子 -> 跳到(0,2)
    # (0,3)有棋子 -> 从(0,2)可跳到(0,4)
    occupied = {(0, 1), (0, 3)}
    reachable = rules.get_all_reachable((0, 0), occupied)
    assert (0, 2) in reachable, "应能到达(0,2)"
    assert (0, 4) in reachable, "应能连跳到(0,4)"
    print(f"可达位置: {reachable}")
    print("连续跳跃测试通过")


def test_is_valid_move():
    print("=== 移动合法性测试 ===")
    board = Board()
    rules = Rules(board)
    occupied = set()
    # 单步移动合法
    assert rules.is_valid_move((0, 0), (1, 0), occupied) == True
    # 非法移动（不相邻）
    assert rules.is_valid_move((0, 0), (2, 0), occupied) == False
    print("移动合法性测试通过")


if __name__ == "__main__":
    test_single_step_moves()
    test_jump_moves()
    test_all_reachable_with_chained_jumps()
    test_is_valid_move()
    print("=" * 40)
    print("Rules 测试全部通过!")
