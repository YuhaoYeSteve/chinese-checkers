#!/usr/bin/env python3
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from chinese_checkers.game.state import GameState
from chinese_checkers.game import PLAYER_COLORS, Board


def test_init_2players():
    print("=== 2人局初始化测试 ===")
    gs = GameState(player_count=2)
    assert gs.player_count == 2
    assert len(gs.players) == 2
    assert gs.current_player_id == 0
    assert gs.game_over == False
    # 每个玩家应有10个棋子
    for p in gs.players:
        assert p.piece_count == 10
    print("2人局初始化测试通过")


def test_turn_rotation():
    print("=== 回合切换测试 ===")
    gs = GameState(player_count=2)
    assert gs.current_player_id == 0
    gs.next_turn()
    assert gs.current_player_id == 1
    gs.next_turn()
    assert gs.current_player_id == 0
    print("回合切换测试通过")


def test_occupied_positions():
    print("=== 占据位置测试 ===")
    gs = GameState(player_count=2)
    occupied = gs.get_occupied_positions()
    assert len(occupied) == 20  # 2人 * 10棋子
    print(f"被占据位置数: {len(occupied)}")
    print("占据位置测试通过")


def test_get_piece_at():
    print("=== 获取棋子测试 ===")
    gs = GameState(player_count=2)
    # 玩家0的起始位置应有棋子
    start_pos = list(Board.get_start_positions(2, 0))[0]
    piece = gs.get_piece_at(start_pos)
    assert piece is not None
    assert piece.player_id == 0
    print("获取棋子测试通过")


def test_move_piece():
    print("=== 移动棋子测试 ===")
    gs = GameState(player_count=2)
    # 找一个可以单步移动的棋子
    start_pos = list(Board.get_start_positions(2, 0))[0]
    piece = gs.get_piece_at(start_pos)
    # 获取合法移动
    valid_moves = gs.get_valid_moves_for_piece(piece)
    assert len(valid_moves) > 0, "初始应有合法移动"
    target = list(valid_moves)[0]
    # 执行移动
    gs.move_piece(piece, target)
    assert piece.position == target
    assert gs.get_piece_at(start_pos) is None
    assert gs.get_piece_at(target) is not None
    print(f"移动棋子从 {start_pos} 到 {target}")
    print("移动棋子测试通过")


def test_history():
    print("=== 历史记录测试 ===")
    gs = GameState(player_count=2)
    start_pos = list(Board.get_start_positions(2, 0))[0]
    piece = gs.get_piece_at(start_pos)
    valid_moves = gs.get_valid_moves_for_piece(piece)
    target = list(valid_moves)[0]
    gs.move_piece(piece, target)
    assert len(gs.move_history) == 1
    assert gs.move_history[0]['from'] == start_pos
    assert gs.move_history[0]['to'] == target
    print("历史记录测试通过")


if __name__ == "__main__":
    test_init_2players()
    test_turn_rotation()
    test_occupied_positions()
    test_get_piece_at()
    test_move_piece()
    test_history()
    print("=" * 40)
    print("GameState 测试全部通过!")
