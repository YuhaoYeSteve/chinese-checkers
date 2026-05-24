#!/usr/bin/env python3
"""验证脚本：检查所有模块导入和基本功能"""

print("=== 验证模块导入 ===")

from chinese_checkers.main import Game
print("main.Game: OK")

from chinese_checkers.game import GameState, Board, Piece, Player, PLAYER_COLORS, Rules, Position, DIRECTIONS
print("game.*: OK")

from chinese_checkers.ui import Renderer, MainMenu, PlayerSelectMenu, GameScreen, Button, draw_text, draw_title
print("ui.*: OK")

print("\n=== 验证 GameState 各种人数 ===")
for count in [2, 3, 4, 6]:
    gs = GameState(player_count=count)
    assert len(gs.players) == count
    assert all(p.piece_count == 10 for p in gs.players)
    print(f"{count}人局: OK")

print("\n=== 验证移动逻辑 ===")
gs = GameState(player_count=2)
piece = gs.get_piece_at(list(Board.get_start_positions(2, 0))[0])
moves = gs.get_valid_moves_for_piece(piece)
assert len(moves) > 0
print(f"合法移动数: {len(moves)}")

print("\n=== 验证 Renderer ===")
import pygame
pygame.init()
screen = pygame.display.set_mode((100, 100))
r = Renderer(screen, gs.board)
print("Renderer: OK")
pygame.quit()

print("\n=== 所有验证通过! ===")
