import os

# 屏幕配置
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
FPS = 60
TITLE = "六角跳棋 - Chinese Checkers"

# 颜色配置（科技感风格）
COLOR_BG = (10, 10, 26)              # 深蓝黑背景 #0a0a1a
COLOR_PANEL = (18, 24, 38)           # 面板背景
COLOR_GRID = (0, 255, 255)           # 棋盘线 青色霓虹 #00ffff
COLOR_HIGHLIGHT = (255, 255, 255)    # 选中高亮 白色脉冲 #ffffff
COLOR_POSSIBLE_MOVE = (0, 255, 0)    # 可移动位置 绿色闪烁 #00ff00
COLOR_TEXT = (220, 230, 240)         # 主文字
COLOR_TEXT_DIM = (120, 140, 170)     # 次要文字
COLOR_ACCENT = (255, 80, 120)        # 强调色（霓虹粉）
COLOR_BUTTON = (30, 40, 60)          # 按钮背景
COLOR_BUTTON_HOVER = (45, 60, 90)    # 按钮悬停
COLOR_BORDER = (60, 80, 120)         # 边框
COLOR_GLOW = (0, 200, 255)           # 发光效果

# 玩家颜色配置（科技感霓虹色）
PLAYER_COLORS = [
    (255, 0, 64),       # 玩家0 - 红 #ff0040
    (0, 255, 128),      # 玩家1 - 绿 #00ff80
    (255, 255, 0),      # 玩家2 - 黄 #ffff00
    (255, 0, 255),      # 玩家3 - 紫 #ff00ff
    (0, 255, 255),      # 玩家4 - 青 #00ffff
    (255, 128, 0),      # 玩家5 - 橙 #ff8000
]

# 棋盘配置
BOARD_RADIUS = 4           # 六角跳棋标准半径（每边4个棋子）
HEX_SIZE = 32              # 六边形格子大小
BOARD_CENTER_X = SCREEN_WIDTH // 2
BOARD_CENTER_Y = SCREEN_HEIGHT // 2 + 20

# VLM API 配置
VLM_API_URL = "https://ark.cn-beijing.volces.com/api/v3/responses"
VLM_API_KEY = os.environ.get("VLM_API_KEY", "2827cdd3-6bdd-4da9-8f3c-ef3fabf3d9c3")
VLM_MODEL = "ep-20260522142810-lzpk2"
VLM_MAX_TOKENS = 500
VLM_TEMPERATURE = 0.7

# AI 配置
AI_MAX_DEPTH = 3
AI_TIME_LIMIT = 5.0        # AI思考时间限制（秒）

# 音效配置
SOUND_ENABLED = True
MUSIC_VOLUME = 0.5
SFX_VOLUME = 0.7
