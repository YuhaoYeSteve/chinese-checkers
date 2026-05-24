import math
import pygame
from typing import List, Tuple, Optional
from ..config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, HEX_SIZE, BOARD_CENTER_X, BOARD_CENTER_Y,
    COLOR_BG, COLOR_GRID, COLOR_HIGHLIGHT, COLOR_POSSIBLE_MOVE, COLOR_GLOW
)
from ..game.board import Board, Position
from ..game.piece import Piece


class Renderer:
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.board = Board()
        self.hex_size = HEX_SIZE
        self.center_x = BOARD_CENTER_X
        self.center_y = BOARD_CENTER_Y
        self.glow_offset = 0.0

    def hex_to_pixel(self, pos: Position) -> Tuple[int, int]:
        q, r = pos
        x = self.hex_size * (math.sqrt(3) * q + math.sqrt(3) / 2 * r)
        y = self.hex_size * (3.0 / 2 * r)
        return int(self.center_x + x), int(self.center_y + y)

    def pixel_to_hex(self, px: int, py: int) -> Position:
        x = (px - self.center_x) / self.hex_size
        y = (py - self.center_y) / self.hex_size
        q = (math.sqrt(3) / 3 * x - 1.0 / 3 * y)
        r = (2.0 / 3 * y)
        return self._hex_round(q, r)

    def _hex_round(self, q: float, r: float) -> Position:
        s = -q - r
        rq, rr, rs = round(q), round(r), round(s)
        dq, dr, ds = abs(rq - q), abs(rr - r), abs(rs - s)
        if dq > dr and dq > ds:
            rq = -rr - rs
        elif dr > ds:
            rr = -rq - rs
        return (int(rq), int(rr))

    def draw_hexagon(self, center: Tuple[int, int], size: int, color: Tuple[int, int, int],
                     width: int = 1, fill: bool = False):
        points = []
        for i in range(6):
            angle = math.pi / 3 * i - math.pi / 6
            x = center[0] + size * math.cos(angle)
            y = center[1] + size * math.sin(angle)
            points.append((x, y))
        if fill:
            pygame.draw.polygon(self.screen, color, points)
        pygame.draw.polygon(self.screen, color, points, width)

    def draw_glow_circle(self, center: Tuple[int, int], radius: int, color: Tuple[int, int, int],
                         intensity: float = 1.0):
        for i in range(3, 0, -1):
            alpha = int(40 * intensity / i)
            glow_surface = pygame.Surface((radius * 2 + i * 8, radius * 2 + i * 8), pygame.SRCALPHA)
            pygame.draw.circle(glow_surface, (*color, alpha),
                               (radius + i * 4, radius + i * 4), radius + i * 4)
            self.screen.blit(glow_surface,
                             (center[0] - radius - i * 4, center[1] - radius - i * 4))

    def draw_board(self, valid_moves: List[Position] = None, selected_piece: Optional[Piece] = None):
        if valid_moves is None:
            valid_moves = []

        # 绘制所有棋盘点位
        for pos in self.board.all_positions:
            pixel_pos = self.hex_to_pixel(pos)
            is_valid_move = pos in valid_moves
            is_selected = selected_piece is not None and selected_piece.position == pos

            if is_selected:
                # 选中棋子位置 - 白色脉冲
                pulse = (math.sin(self.glow_offset * 4) + 1) / 2
                glow_color = (
                    int(255 * pulse),
                    int(255 * pulse),
                    int(255 * pulse)
                )
                self.draw_glow_circle(pixel_pos, self.hex_size - 4, glow_color, 0.8)
                self.draw_hexagon(pixel_pos, self.hex_size - 2, COLOR_HIGHLIGHT, 2)
            elif is_valid_move:
                # 可移动位置 - 绿色闪烁
                pulse = (math.sin(self.glow_offset * 3) + 1) / 2
                glow_color = (
                    int(COLOR_POSSIBLE_MOVE[0] * pulse),
                    int(COLOR_POSSIBLE_MOVE[1] * pulse),
                    int(COLOR_POSSIBLE_MOVE[2] * pulse)
                )
                self.draw_glow_circle(pixel_pos, self.hex_size - 6, glow_color, 0.6)
                self.draw_hexagon(pixel_pos, self.hex_size - 4, glow_color, 2)
            else:
                # 普通棋盘格
                self.draw_hexagon(pixel_pos, self.hex_size - 4, COLOR_GRID, 1)

    def draw_piece(self, piece: Piece, is_current_player: bool = False):
        pixel_pos = self.hex_to_pixel(piece.position)
        radius = self.hex_size - 8

        # 发光效果
        if is_current_player:
            self.draw_glow_circle(pixel_pos, radius, piece.color, 0.5)

        # 棋子主体
        pygame.draw.circle(self.screen, piece.color, pixel_pos, radius)

        # 内部高光
        highlight_color = (
            min(255, piece.color[0] + 60),
            min(255, piece.color[1] + 60),
            min(255, piece.color[2] + 60)
        )
        pygame.draw.circle(self.screen, highlight_color,
                           (pixel_pos[0] - 3, pixel_pos[1] - 3), radius // 2)

        # 边框
        border_color = (
            max(0, piece.color[0] - 40),
            max(0, piece.color[1] - 40),
            max(0, piece.color[2] - 40)
        )
        pygame.draw.circle(self.screen, border_color, pixel_pos, radius, 2)

    def draw_pieces(self, pieces: List[Piece], current_player_id: int):
        for piece in pieces:
            is_current = piece.player_id == current_player_id
            self.draw_piece(piece, is_current)

    def draw_background(self):
        self.screen.fill(COLOR_BG)

    def update(self, dt: float):
        self.glow_offset += dt * 2

    def get_hex_at_pixel(self, px: int, py: int) -> Optional[Position]:
        hex_pos = self.pixel_to_hex(px, py)
        if self.board.is_valid_pos(hex_pos):
            pixel_pos = self.hex_to_pixel(hex_pos)
            dist = math.sqrt((px - pixel_pos[0]) ** 2 + (py - pixel_pos[1]) ** 2)
            if dist < self.hex_size:
                return hex_pos
        return None
