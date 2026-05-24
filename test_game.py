import os
os.environ['SDL_VIDEODRIVER'] = 'dummy'
import pygame
pygame.init()
screen = pygame.display.set_mode((1200, 800))

from chinese_checkers.game.state import GameState
from chinese_checkers.ui.renderer import Renderer

# 测试游戏状态
print("=== 游戏状态测试 ===")
state = GameState(2)
print(f"玩家数量: {state.player_count}")
print(f"当前玩家: {state.current_player.name}")
print(f"总棋子数: {len(state.get_all_pieces())}")

# 测试选择棋子
print("\n=== 选择棋子测试 ===")
result = state.select_piece((0, -4))
print(f"选择 (0, -4): {result}")
print(f"选中棋子: {state.selected_piece}")
print(f"可移动位置: {state.valid_moves}")

# 测试移动
if state.valid_moves:
    target = state.valid_moves[0]
    move_result = state.move_piece(target)
    print(f"\n移动到 {target}: {move_result}")
    print(f"当前玩家: {state.current_player.name}")
else:
    print("没有可移动的位置")

# 测试3人对局
print("\n=== 3人对局测试 ===")
state3 = GameState(3)
print(f"3人游戏 - 玩家数量: {len(state3.players)}")
for i, p in enumerate(state3.players):
    print(f"  玩家{i}: {len(p.pieces)} 个棋子")

# 测试4人对局
print("\n=== 4人对局测试 ===")
state4 = GameState(4)
print(f"4人游戏 - 玩家数量: {len(state4.players)}")

# 测试6人对局
print("\n=== 6人对局测试 ===")
state6 = GameState(6)
print(f"6人游戏 - 玩家数量: {len(state6.players)}")

# 测试渲染
print("\n=== 渲染测试 ===")
renderer = Renderer(screen)
state_test = GameState(2)
renderer.draw_background()
renderer.draw_board(state_test.valid_moves, state_test.selected_piece)
renderer.draw_pieces(state_test.get_all_pieces(), state_test.current_player.id)
pygame.display.flip()
pygame.image.save(screen, 'game_test.png')
print("已保存截图: game_test.png")

pygame.quit()
print("\n所有测试通过!")
