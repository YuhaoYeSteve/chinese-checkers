#!/usr/bin/env python3
"""
测试脚本：生成棋盘截图，验证棋子初始位置是否正确
"""

import sys
import os
project_root = os.path.dirname(os.path.abspath(__file__))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

import pygame
from chinese_checkers.game import GameState
from chinese_checkers.ui.renderer import Renderer

pygame.init()

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 700
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Board Test")

# 创建2人对局的游戏状态
game_state = GameState(player_count=2)
renderer = Renderer(screen, game_state.board, cell_size=28)

# 渲染一帧
screen.fill((10, 10, 26))

# 收集所有棋子
all_pieces = []
for player in game_state.players:
    all_pieces.extend(player.pieces)

# 渲染棋盘
renderer.render_board()

# 渲染棋子
renderer.render_pieces(all_pieces)

# 保存截图
pygame.image.save(screen, "board_test_2players.png")
print("已保存 2人对局截图: board_test_2players.png")

# 打印每个玩家的棋子位置
for player in game_state.players:
    print(f"\n玩家 {player.id} ({player.name}) 的棋子位置:")
    for piece in player.pieces:
        print(f"  {piece.position}")

# 再测试6人对局
print("\n" + "="*50)
game_state6 = GameState(player_count=6)
renderer6 = Renderer(screen, game_state6.board, cell_size=28)

screen.fill((10, 10, 26))
all_pieces6 = []
for player in game_state6.players:
    all_pieces6.extend(player.pieces)

renderer6.render_board()
renderer6.render_pieces(all_pieces6)

pygame.image.save(screen, "board_test_6players.png")
print("已保存 6人对局截图: board_test_6players.png")

for player in game_state6.players:
    print(f"\n玩家 {player.id} ({player.name}) 的棋子位置:")
    for piece in player.pieces:
        print(f"  {piece.position}")

pygame.quit()
print("\n完成！请查看截图文件。")
