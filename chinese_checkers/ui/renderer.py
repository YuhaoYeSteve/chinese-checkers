"""
六角跳棋渲染器

使用 Pygame 渲染棋盘、棋子、高亮效果。
科技感视觉风格：暗色背景 + 霓虹光效。
"""

import math
import pygame
from typing import Tuple, Set, List, Optional
from chinese_checkers.game import Board, Piece, Player, PLAYER_COLORS, Position

# 视觉规格
BG_COLOR = (10, 10, 26)          # #0a0a1a 深蓝黑
GRID_COLOR = (0, 255, 255)       # #00ffff 青色霓虹
GRID_COLOR_DIM = (0, 100, 100)   # 暗淡网格线
HIGHLIGHT_COLOR = (255, 255, 255)  # #ffffff 白色脉冲
VALID_MOVE_COLOR = (0, 255, 0)   # #00ff00 绿色闪烁

# 玩家颜色 RGB
PLAYER_COLOR_RGB = [
    (255, 0, 64),    # 红
    (0, 255, 128),   # 绿
    (255, 255, 0),   # 黄
    (255, 0, 255),   # 紫
    (0, 255, 255),   # 青
    (255, 128, 0),   # 橙
]

# 六边形方向（用于绘制六边形）
HEX_ANGLES = [math.pi / 3 * i for i in range(6)]


class Renderer:
    """
    跳棋渲染器

    负责将游戏状态渲染到 Pygame 屏幕上。
    """

    def __init__(self, screen: pygame.Surface, board: Board, cell_size: int = 28):
        """
        初始化渲染器

        Args:
            screen: Pygame 屏幕表面
            board: 棋盘实例
            cell_size: 六边形单元大小（像素）
        """
        self._screen = screen
        self._board = board
        self._cell_size = cell_size
        self._hex_radius = cell_size * 0.9
        self._piece_radius = cell_size * 0.7

        # 计算棋盘中心偏移
        self._center_x = screen.get_width() // 2
        self._center_y = screen.get_height() // 2 + 20

        # 动画时间
        self._time = 0.0

    @property
    def cell_size(self) -> int:
        return self._cell_size

    def update_time(self, dt: float) -> None:
        """更新时间（用于动画）"""
        self._time += dt

    def _axial_to_pixel(self, pos: Position) -> Tuple[int, int]:
        """
        将轴向坐标 (q, r) 转换为屏幕像素坐标

        使用尖顶六边形布局（pointy-top）。
        """
        q, r = pos
        x = self._cell_size * (math.sqrt(3) * q + math.sqrt(3) / 2 * r)
        y = self._cell_size * (3.0 / 2 * r)
        return int(self._center_x + x), int(self._center_y + y)

    def _draw_hexagon(self, center: Tuple[int, int], radius: float,
                      color: Tuple[int, int, int], width: int = 1,
                      fill: bool = False) -> None:
        """绘制六边形"""
        points = []
        for angle in HEX_ANGLES:
            px = center[0] + radius * math.cos(angle)
            py = center[1] + radius * math.sin(angle)
            points.append((px, py))
        if fill:
            pygame.draw.polygon(self._screen, color, points)
        pygame.draw.polygon(self._screen, color, points, width)

    def _draw_glow_circle(self, center: Tuple[int, int], radius: float,
                          color: Tuple[int, int, int], glow_radius: float = 8) -> None:
        """绘制带霓虹光效的圆"""
        # 外发光（多层半透明）
        for i in range(3, 0, -1):
            glow_r = radius + glow_radius * i
            alpha = max(10, 60 - i * 15)
            glow_surface = pygame.Surface((int(glow_r * 2), int(glow_r * 2)), pygame.SRCALPHA)
            glow_color = (*color, alpha)
            pygame.draw.circle(glow_surface, glow_color, (int(glow_r), int(glow_r)), int(glow_r))
            self._screen.blit(glow_surface,
                              (int(center[0] - glow_r), int(center[1] - glow_r)))
        # 实心圆
        pygame.draw.circle(self._screen, color, center, int(radius))
        # 高光
        highlight = (min(255, color[0] + 80), min(255, color[1] + 80), min(255, color[2] + 80))
        pygame.draw.circle(self._screen, highlight,
                           (int(center[0] - radius * 0.25), int(center[1] - radius * 0.25)),
                           int(radius * 0.35))

    def render_board(self, valid_moves: Optional[Set[Position]] = None) -> None:
        """
        渲染棋盘网格

        Args:
            valid_moves: 可移动位置集合（用于高亮提示）
        """
        valid_moves = valid_moves or set()

        for pos in self._board.all_positions:
            pixel = self._axial_to_pixel(pos)

            if pos in valid_moves:
                # 可移动位置：绿色闪烁
                pulse = abs(math.sin(self._time * 4))
                color = (
                    int(VALID_MOVE_COLOR[0] * (0.3 + 0.7 * pulse)),
                    int(VALID_MOVE_COLOR[1] * (0.3 + 0.7 * pulse)),
                    int(VALID_MOVE_COLOR[2] * (0.3 + 0.7 * pulse)),
                )
                self._draw_hexagon(pixel, self._hex_radius, color, width=2)
            else:
                # 普通网格点
                self._draw_hexagon(pixel, self._hex_radius, GRID_COLOR_DIM, width=1)

    def render_pieces(self, pieces: List[Piece],
                      selected_piece: Optional[Piece] = None) -> None:
        """
        渲染所有棋子

        Args:
            pieces: 所有要渲染的棋子
            selected_piece: 当前选中的棋子（白色高亮）
        """
        for piece in pieces:
            pixel = self._axial_to_pixel(piece.position)
            color = PLAYER_COLOR_RGB[piece.player_id % len(PLAYER_COLOR_RGB)]

            if selected_piece and piece == selected_piece:
                # 选中高亮：白色脉冲
                pulse = 0.5 + 0.5 * abs(math.sin(self._time * 6))
                glow = 12 * pulse
                self._draw_glow_circle(pixel, self._piece_radius, color, glow_radius=glow)
                # 白色外圈
                pygame.draw.circle(self._screen, HIGHLIGHT_COLOR, pixel,
                                   int(self._piece_radius + 4), width=2)
            else:
                self._draw_glow_circle(pixel, self._piece_radius, color)

    def render_hud(self, current_player: Player, game_over: bool = False,
                   winners: Optional[List[int]] = None) -> None:
        """
        渲染游戏内 HUD

        Args:
            current_player: 当前回合玩家
            game_over: 游戏是否结束
            winners: 获胜玩家ID列表
        """
        font = pygame.font.SysFont("microsoftyahei", 24)
        if font is None:
            font = pygame.font.Font(None, 28)

        if game_over and winners:
            text = f"游戏结束! 获胜者: 玩家 {winners[0] + 1}"
            color = (255, 215, 0)
        else:
            text = f"当前回合: {current_player.name}"
            color = PLAYER_COLOR_RGB[current_player.id]

        surface = font.render(text, True, color)
        self._screen.blit(surface, (20, 20))

    def render(self, game_state,
               selected_piece: Optional[Piece] = None,
               valid_moves: Optional[Set[Position]] = None) -> None:
        """
        渲染完整游戏画面

        Args:
            game_state: GameState 实例
            selected_piece: 选中的棋子
            valid_moves: 合法移动位置
        """
        # 清屏
        self._screen.fill(BG_COLOR)

        # 收集所有棋子
        all_pieces: List[Piece] = []
        for player in game_state.players:
            all_pieces.extend(player.pieces)

        # 渲染棋盘
        self.render_board(valid_moves)

        # 渲染棋子
        self.render_pieces(all_pieces, selected_piece)

        # 渲染 HUD
        self.render_hud(game_state.current_player, game_state.game_over, game_state.winners)

    def get_position_at_pixel(self, pixel: Tuple[int, int]) -> Optional[Position]:
        """
        将屏幕像素坐标转换为棋盘轴向坐标

        Args:
            pixel: 屏幕坐标 (x, y)

        Returns:
            最近的棋盘位置，如果没有则返回 None
        """
        x, y = pixel
        # 逆向转换
        dx = x - self._center_x
        dy = y - self._center_y

        r = dy / (self._cell_size * 1.5)
        q = (dx / (self._cell_size * math.sqrt(3))) - r / 2

        # 四舍五入到最近的整数坐标
        x3 = q
        z3 = r
        y3 = -x3 - z3

        rx = round(x3)
        ry = round(y3)
        rz = round(z3)

        # 修正舍入误差
        dx_diff = abs(rx - x3)
        dy_diff = abs(ry - y3)
        dz_diff = abs(rz - z3)

        if dx_diff > dy_diff and dx_diff > dz_diff:
            rx = -ry - rz
        elif dy_diff > dz_diff:
            ry = -rx - rz
        else:
            rz = -rx - ry

        pos = (rx, rz)
        if self._board.is_valid_pos(pos):
            # 检查是否在点击范围内
            px, py = self._axial_to_pixel(pos)
            dist = math.hypot(x - px, y - py)
            if dist <= self._hex_radius:
                return pos
        return None
