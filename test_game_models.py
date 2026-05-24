#!/usr/bin/env python3
"""测试棋盘、棋子和玩家数据模型"""

from chinese_checkers.game import Board, Piece, Player, PLAYER_COLORS


def test_board():
    print("=== Board 测试 ===")
    board = Board()
    print(f"棋盘点位总数: {board.position_count}")
    assert board.position_count == 121, f"棋盘点位数应为121，实际{board.position_count}"

    # 测试邻接关系
    neighbors = board.get_neighbors((0, 0))
    print(f"中心点(0,0)的邻居: {neighbors}")
    assert len(neighbors) == 6, "中心点应有6个邻居"

    edge_neighbors = board.get_neighbors((0, -5))
    print(f"角点(0,-5)的邻居: {edge_neighbors}")

    # 测试 is_valid_pos
    assert board.is_valid_pos((0, 0)) == True
    assert board.is_valid_pos((0, -6)) == False  # 角尖被移除
    assert (0, 0) in board

    # 测试距离
    dist = board.get_distance((0, 0), (0, 5))
    print(f"(0,0) 到 (0,5) 的距离: {dist}")

    # 测试跳跃
    occupied = {(0, 1), (1, 0)}
    jumps = board.get_jump_destinations((0, 0), occupied)
    print(f"从(0,0)跳过occupied={occupied}可达: {jumps}")

    print("Board 测试通过!\n")


def test_start_and_target_positions():
    print("=== 起始位置和目标位置测试 ===")

    # 2人对局
    print("\n--- 2人对局 ---")
    p0_start = Board.get_start_positions(2, 0)
    p1_start = Board.get_start_positions(2, 1)
    print(f"玩家0起始位置数: {len(p0_start)}")
    print(f"玩家1起始位置数: {len(p1_start)}")
    assert len(p0_start) == 10, f"玩家应有10个起始位置，实际{len(p0_start)}"
    assert len(p1_start) == 10

    p0_target = Board.get_target_positions(2, 0)
    p1_target = Board.get_target_positions(2, 1)
    assert p0_target == p1_start, "玩家0的目标应是玩家1的起始位置"
    assert p1_target == p0_start, "玩家1的目标应是玩家0的起始位置"
    print("目标位置验证通过")

    # 3人对局
    print("\n--- 3人对局 ---")
    for i in range(3):
        start = Board.get_start_positions(3, i)
        target = Board.get_target_positions(3, i)
        print(f"玩家{i}: 起始{len(start)}个, 目标{len(target)}个")
        assert len(start) == 10

    # 4人对局
    print("\n--- 4人对局 ---")
    for i in range(4):
        start = Board.get_start_positions(4, i)
        target = Board.get_target_positions(4, i)
        print(f"玩家{i}: 起始{len(start)}个, 目标{len(target)}个")
        assert len(start) == 10

    # 6人对局
    print("\n--- 6人对局 ---")
    for i in range(6):
        start = Board.get_start_positions(6, i)
        target = Board.get_target_positions(6, i)
        print(f"玩家{i}: 起始{len(start)}个, 目标{len(target)}个")
        assert len(start) == 10

    print("\n起始位置和目标位置测试通过!\n")


def test_piece():
    print("=== Piece 测试 ===")
    piece = Piece((0, 0), 0, PLAYER_COLORS[0])
    print(f"棋子: {piece}")
    print(f"位置: {piece.position}, q={piece.q}, r={piece.r}")
    print(f"玩家ID: {piece.player_id}, 颜色: {piece.color}")

    piece.move_to((1, 1))
    print(f"移动后位置: {piece.position}")
    assert piece.position == (1, 1)

    # 测试相等性
    p2 = Piece((1, 1), 0, PLAYER_COLORS[0])
    assert piece == p2

    print("Piece 测试通过!\n")


def test_player():
    print("=== Player 测试 ===")
    player = Player(0, PLAYER_COLORS[0], "小红")
    print(f"玩家: {player}")
    print(f"颜色: {player.color}")

    # 添加棋子
    for pos in Board.get_start_positions(2, 0):
        p = Piece(pos, 0, PLAYER_COLORS[0])
        player.add_piece(p)
    print(f"添加棋子后数量: {player.piece_count}")
    assert player.piece_count == 10

    # 测试 get_piece_at
    p = player.get_piece_at((0, -5))
    print(f"位置(0,-5)的棋子: {p}")
    assert p is not None

    # 测试 has_won（初始状态不应获胜）
    target = Board.get_target_positions(2, 0)
    print(f"初始是否获胜: {player.has_won(target)}")
    assert player.has_won(target) == False

    print("Player 测试通过!\n")


def test_player_colors():
    print("=== PLAYER_COLORS 测试 ===")
    assert len(PLAYER_COLORS) == 6
    for i, c in enumerate(PLAYER_COLORS):
        print(f"  玩家{i}: {c}")
    print("PLAYER_COLORS 测试通过!\n")


def test_error_handling():
    print("=== 错误处理测试 ===")

    # 非法玩家数量
    try:
        Board.get_start_positions(5, 0)
        assert False, "应抛出 ValueError"
    except ValueError as e:
        print(f"非法玩家数量5: {e}")

    # 非法玩家ID
    try:
        Board.get_start_positions(2, 2)
        assert False, "应抛出 ValueError"
    except ValueError as e:
        print(f"非法玩家ID 2（2人局）: {e}")

    print("错误处理测试通过!\n")


if __name__ == "__main__":
    test_board()
    test_start_and_target_positions()
    test_piece()
    test_player()
    test_player_colors()
    test_error_handling()
    print("=" * 40)
    print("所有测试全部通过!")
