"""
六角跳棋 Canvas 渲染器

使用 HTML5 Canvas API 渲染棋盘、棋子、高亮效果。
科技感视觉风格：暗色背景 + 霓虹光效。
"""

import math
from browser import document, html
from chinese_checkers_game import Board, Piece, Player, PLAYER_COLORS, Position

# 视觉规格
BG_COLOR = (10, 10, 26)
GRID_COLOR = (0, 255, 255)
GRID_COLOR_DIM = (0, 100, 100)
HIGHLIGHT_COLOR = (255, 255, 255)
VALID_MOVE_COLOR = (0, 255, 0)

# 玩家颜色 RGB
PLAYER_COLOR_RGB = [
    (255, 0, 64),
    (0, 255, 128),
    (255, 255, 0),
    (255, 0, 255),
    (0, 255, 255),
    (255, 128, 0),
]

# 六边形方向（用于绘制六边形）
HEX_ANGLES = [math.pi / 3 * i for i in range(6)]


def rgb_to_css(color):
    return f"rgb({color[0]}, {color[1]}, {color[2]})"


def rgba_to_css(color, alpha):
    return f"rgba({color[0]}, {color[1]}, {color[2]}, {alpha})"


class CanvasRenderer:
    """跳棋 Canvas 渲染器"""

    def __init__(self, canvas, board, cell_size=22):
        self._canvas = canvas
        self._ctx = canvas.getContext("2d")
        self._board = board
        self._cell_size = cell_size
        self._hex_radius = cell_size * 0.9
        self._piece_radius = cell_size * 0.7

        self._center_x = canvas.width // 2
        self._center_y = canvas.height // 2 + 20

        self._time = 0.0

    @property
    def cell_size(self):
        return self._cell_size

    def update_time(self, dt):
        self._time += dt

    def _axial_to_pixel(self, pos):
        q, r = pos
        x = self._cell_size * (3.0 / 2 * q)
        y = self._cell_size * (math.sqrt(3) / 2 * q + math.sqrt(3) * r)
        return (self._center_x + x, self._center_y + y)

    def _draw_hexagon(self, center, radius, color, width=1, fill=False):
        ctx = self._ctx
        ctx.beginPath()
        for i, angle in enumerate(HEX_ANGLES):
            px = center[0] + radius * math.cos(angle)
            py = center[1] + radius * math.sin(angle)
            if i == 0:
                ctx.moveTo(px, py)
            else:
                ctx.lineTo(px, py)
        ctx.closePath()
        ctx.strokeStyle = rgb_to_css(color)
        ctx.lineWidth = width
        ctx.stroke()
        if fill:
            ctx.fillStyle = rgb_to_css(color)
            ctx.fill()

    def _draw_glow_circle(self, center, radius, color, glow_radius=8):
        ctx = self._ctx
        # 外发光（多层径向渐变）
        for i in range(3, 0, -1):
            gr = radius + glow_radius * i
            gradient = ctx.createRadialGradient(
                center[0], center[1], radius,
                center[0], center[1], gr
            )
            alpha = max(0.04, 0.24 - i * 0.06)
            gradient.addColorStop(0, rgba_to_css(color, alpha))
            gradient.addColorStop(1, "rgba(0,0,0,0)")
            ctx.fillStyle = gradient
            ctx.fillRect(center[0] - gr, center[1] - gr, gr * 2, gr * 2)
        # 实心圆
        ctx.beginPath()
        ctx.arc(float(center[0]), float(center[1]), float(radius), 0.0, 6.28318530718)
        ctx.fillStyle = rgb_to_css(color)
        ctx.fill()
        # 高光
        highlight = (
            min(255, color[0] + 80),
            min(255, color[1] + 80),
            min(255, color[2] + 80),
        )
        ctx.beginPath()
        ctx.arc(
            float(center[0] - radius * 0.25),
            float(center[1] - radius * 0.25),
            float(radius * 0.35),
            0.0, 6.28318530718
        )
        ctx.fillStyle = rgb_to_css(highlight)
        ctx.fill()

    def render_board(self, valid_moves=None):
        valid_moves = valid_moves or set()
        for pos in self._board.all_positions:
            pixel = self._axial_to_pixel(pos)
            if pos in valid_moves:
                pulse = abs(math.sin(self._time * 4))
                color = (
                    int(VALID_MOVE_COLOR[0] * (0.3 + 0.7 * pulse)),
                    int(VALID_MOVE_COLOR[1] * (0.3 + 0.7 * pulse)),
                    int(VALID_MOVE_COLOR[2] * (0.3 + 0.7 * pulse)),
                )
                self._draw_hexagon(pixel, self._hex_radius, color, width=2)
            else:
                self._draw_hexagon(pixel, self._hex_radius, GRID_COLOR_DIM, width=1)

    def render_pieces(self, pieces, selected_piece=None):
        ctx = self._ctx
        # 测试：强制在画布中心画一个红色方块
        ctx.fillStyle = "#ff0000"
        ctx.fillRect(400, 300, 100, 100)

        for piece in pieces:
            pixel = self._axial_to_pixel(piece.position)
            color = PLAYER_COLOR_RGB[piece.player_id % len(PLAYER_COLOR_RGB)]

            if selected_piece and piece == selected_piece:
                pulse = 0.5 + 0.5 * abs(math.sin(self._time * 6))
                glow = 12 * pulse
                self._draw_glow_circle(pixel, self._piece_radius, color, glow_radius=glow)
                # 白色外圈
                ctx.beginPath()
                ctx.arc(float(pixel[0]), float(pixel[1]), float(self._piece_radius + 4), 0.0, 6.28318530718)
                ctx.strokeStyle = rgb_to_css(HIGHLIGHT_COLOR)
                ctx.lineWidth = 2
                ctx.stroke()
            else:
                self._draw_glow_circle(pixel, self._piece_radius, color)

    def render_hud(self, current_player, game_over=False, winners=None):
        ctx = self._ctx
        ctx.font = '24px "Hiragino Sans GB", "PingFang SC", "Microsoft YaHei", sans-serif'
        if game_over and winners:
            text = f"游戏结束! 获胜者: 玩家 {winners[0] + 1}"
            color = "#ffd700"
        else:
            text = f"当前回合: {current_player.name}"
            c = PLAYER_COLOR_RGB[current_player.id]
            color = rgb_to_css(c)
        ctx.fillStyle = color
        ctx.fillText(text, 20, 36)

    def render(self, game_state, selected_piece=None, valid_moves=None):
        ctx = self._ctx
        # 清屏
        ctx.fillStyle = rgb_to_css(BG_COLOR)
        ctx.fillRect(0, 0, self._canvas.width, self._canvas.height)

        # 收集所有棋子
        all_pieces = []
        players = game_state.players
        for player in players:
            pieces = player.pieces
            all_pieces.extend(pieces)

        # 调试：显示棋子数量
        ctx.font = '14px sans-serif'
        ctx.fillStyle = '#ffffff'
        ctx.fillText(f"Players: {len(players)}, Pieces: {len(all_pieces)}", 20, 60)

        # 渲染棋盘
        self.render_board(valid_moves)

        # 测试：画一个红色方块（在棋盘渲染之后）
        ctx.fillStyle = "#ff0000"
        ctx.fillRect(400, 300, 100, 100)

        # 渲染棋子
        self.render_pieces(all_pieces, selected_piece)

        # 渲染 HUD
        self.render_hud(game_state.current_player, game_state.game_over, game_state.winners)

    def get_position_at_pixel(self, pixel):
        x, y = pixel
        dx = x - self._center_x
        dy = y - self._center_y

        q = dx / (self._cell_size * 1.5)
        r = (dy / (self._cell_size * math.sqrt(3))) - q / 2

        x3 = q
        z3 = r
        y3 = -x3 - z3

        rx = round(x3)
        ry = round(y3)
        rz = round(z3)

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
            px, py = self._axial_to_pixel(pos)
            dist = math.hypot(x - px, y - py)
            if dist <= self._hex_radius:
                return pos
        return None
