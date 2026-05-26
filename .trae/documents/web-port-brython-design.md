# 六角跳棋 Web 端迁移设计文档

## 1. 项目概述

将现有的基于 Pygame 的六角跳棋游戏迁移到 Web 端运行，使用 Brython 技术在浏览器中直接执行 Python 代码。

## 2. 技术方案

### 2.1 核心技术栈

- **Brython**: Python 到 JavaScript 的转译器，让 Python 代码在浏览器中运行
- **HTML5 Canvas**: 替代 Pygame 的渲染层
- **原生 HTML/CSS**: 菜单和 UI 组件

### 2.2 架构设计

```
┌─────────────────────────────────────────┐
│              浏览器 (Browser)              │
│  ┌───────────────────────────────────┐  │
│  │         Brython 运行时              │  │
│  │  ┌─────────────┐ ┌─────────────┐ │  │
│  │  │  game/ 逻辑  │ │  web_ui/    │ │  │
│  │  │  (复用)      │ │  (重写)     │ │  │
│  │  │  board.py   │ │  renderer   │ │  │
│  │  │  rules.py   │ │  game_screen│ │  │
│  │  │  state.py   │ │  menu       │ │  │
│  │  │  ...        │ │  components │ │  │
│  │  └─────────────┘ └─────────────┘ │  │
│  └───────────────────────────────────┘  │
│              HTML5 Canvas                │
└─────────────────────────────────────────┘
```

### 2.3 文件结构

```
chinese_checkers/
├── game/              # 纯逻辑层（完全复用，无需修改）
│   ├── __init__.py
│   ├── board.py
│   ├── piece.py
│   ├── player.py
│   ├── rules.py
│   └── state.py
├── web/               # Web 端入口和静态资源
│   ├── index.html     # 主入口页面
│   ├── css/
│   │   └── style.css  # 样式文件
│   └── js/
│       └── main.py    # Brython 主程序（替代 main.py）
└── ui/                # 原 Pygame UI（保留不变）
```

## 3. 模块设计

### 3.1 复用模块（game/ 目录）

| 文件 | 改动 | 说明 |
|------|------|------|
| `board.py` | 无 | 棋盘数据模型，纯 Python 逻辑 |
| `piece.py` | 无 | 棋子数据模型 |
| `player.py` | 无 | 玩家数据模型 |
| `rules.py` | 无 | 规则引擎 |
| `state.py` | 无 | 游戏状态管理 |

### 3.2 重写模块（web/js/ 目录）

#### 3.2.1 CanvasRenderer（替代 renderer.py）

职责：使用 HTML5 Canvas API 渲染棋盘、棋子、高亮效果

关键方法：
- `__init__(canvas, board, cell_size)` - 初始化渲染器
- `_axial_to_pixel(pos)` - 轴向坐标转像素坐标（复用原算法）
- `render_board(valid_moves)` - 渲染棋盘网格
- `render_pieces(pieces, selected_piece)` - 渲染棋子
- `render_hud(current_player, game_over, winners)` - 渲染 HUD
- `get_position_at_pixel(pixel)` - 像素坐标转棋盘位置
- `clear()` - 清屏

渲染实现对照：

| Pygame 原实现 | Brython Canvas 实现 |
|--------------|-------------------|
| `pygame.draw.polygon()` | `canvas.ctx.beginPath()` + `lineTo()` + `stroke()` |
| `pygame.draw.circle()` | `canvas.ctx.arc()` + `fill()` |
| `pygame.Surface()` + `blit()` | 创建 offscreen canvas 或直接用 `fillStyle` + `fillRect()` |
| `font.render()` + `blit()` | `canvas.ctx.fillText()` |
| `screen.fill(BG_COLOR)` | `canvas.ctx.fillRect(0, 0, w, h)` |

#### 3.2.2 WebGameScreen（替代 game_screen.py）

职责：管理游戏内的 Canvas 交互和渲染

关键方法：
- `__init__(canvas, game_state, on_quit_to_menu)` - 初始化
- `handle_click(event)` - 处理 Canvas 点击事件
- `update(dt)` - 更新动画（使用 `requestAnimationFrame` 时间戳）
- `draw()` - 渲染游戏画面

#### 3.2.3 WebMenu / WebPlayerSelect（替代 menu.py）

职责：主菜单和玩家数量选择

实现方式：使用 HTML/CSS 构建菜单界面，而非 Canvas 绘制

- 主菜单："开始游戏"、"退出"按钮
- 玩家选择：2/3/4/6 人对局选项

#### 3.2.4 WebComponents（替代 components.py）

职责：通用 UI 组件

- 按钮：使用 HTML `<button>` 元素 + CSS 样式
- 文字：使用 HTML 元素或 Canvas `fillText`

#### 3.2.5 WebMain（替代 main.py）

职责：Brython 入口程序

流程：
1. 导入 Brython 和 game 模块
2. 初始化 Canvas
3. 显示主菜单（HTML）
4. 处理场景切换（菜单 -> 玩家选择 -> 游戏）
5. 游戏循环使用 `requestAnimationFrame`

## 4. 坐标与渲染系统

### 4.1 轴向坐标转像素坐标

复用原 `renderer.py` 中的 `_axial_to_pixel` 算法：

```python
def _axial_to_pixel(self, pos):
    q, r = pos
    x = self.cell_size * (3.0 / 2 * q)
    y = self.cell_size * (math.sqrt(3) / 2 * q + math.sqrt(3) * r)
    return (self.center_x + x, self.center_y + y)
```

### 4.2 六边形绘制

使用 Canvas API 绘制六边形：

```python
def draw_hexagon(ctx, center, radius, color, width=1):
    ctx.beginPath()
    for i in range(6):
        angle = math.pi / 3 * i
        x = center[0] + radius * math.cos(angle)
        y = center[1] + radius * math.sin(angle)
        if i == 0:
            ctx.moveTo(x, y)
        else:
            ctx.lineTo(x, y)
    ctx.closePath()
    ctx.strokeStyle = color
    ctx.lineWidth = width
    ctx.stroke()
```

### 4.3 霓虹光效圆

使用 Canvas 径向渐变模拟：

```python
def draw_glow_circle(ctx, center, radius, color, glow_radius=8):
    # 外发光（多层径向渐变）
    for i in range(3, 0, -1):
        gr = radius + glow_radius * i
        gradient = ctx.createRadialGradient(
            center[0], center[1], radius,
            center[0], center[1], gr
        )
        alpha = max(0.04, 0.24 - i * 0.06)
        gradient.addColorStop(0, f"rgba({color[0]}, {color[1]}, {color[2]}, {alpha})")
        gradient.addColorStop(1, "rgba(0,0,0,0)")
        ctx.fillStyle = gradient
        ctx.fillRect(center[0] - gr, center[1] - gr, gr * 2, gr * 2)
    # 实心圆
    ctx.beginPath()
    ctx.arc(center[0], center[1], radius, 0, 2 * math.pi)
    ctx.fillStyle = f"rgb({color[0]}, {color[1]}, {color[2]})"
    ctx.fill()
```

## 5. 事件系统

### 5.1 事件映射

| Pygame 事件 | Brython/DOM 事件 |
|------------|-----------------|
| `pygame.MOUSEBUTTONDOWN` | `canvas.bind("click", handler)` |
| `pygame.MOUSEMOTION` | `canvas.bind("mousemove", handler)` |
| `pygame.KEYDOWN` | `document.bind("keydown", handler)` |
| `pygame.QUIT` | 无需处理（浏览器关闭） |

### 5.2 游戏循环

使用 `requestAnimationFrame` 替代 Pygame 的时钟循环：

```python
def game_loop(timestamp):
    dt = (timestamp - last_time) / 1000.0  # 秒
    last_time = timestamp
    
    # 更新
    game_screen.update(dt)
    
    # 渲染
    game_screen.draw()
    
    if running:
        window.requestAnimationFrame(game_loop)
```

## 6. 场景管理

使用 HTML 元素的显示/隐藏来管理场景切换：

- `#main-menu` - 主菜单（HTML 按钮）
- `#player-select` - 玩家选择（HTML 按钮）
- `#game-container` - 游戏画面（Canvas）

切换逻辑：
```python
def show_scene(scene_name):
    document["main-menu"].style.display = "none"
    document["player-select"].style.display = "none"
    document["game-container"].style.display = "none"
    document[scene_name].style.display = "block"
```

## 7. 中文字体处理

在 HTML 中通过 CSS 设置中文字体回退：

```css
body {
    font-family: "Hiragino Sans GB", "PingFang SC", "STHeiti", "Heiti SC", 
                 "Microsoft YaHei", "SimHei", sans-serif;
}
```

Canvas 文字渲染使用相同的字体栈。

## 8. 文件清单与依赖

### 8.1 新建文件

| 文件 | 说明 |
|------|------|
| `web/index.html` | 主入口，加载 Brython 和 Canvas |
| `web/css/style.css` | 科技感暗色主题样式 |
| `web/js/main.py` | Brython 主程序 |
| `web/js/canvas_renderer.py` | Canvas 渲染器 |
| `web/js/web_game_screen.py` | 游戏画面管理 |
| `web/js/web_menu.py` | 菜单逻辑（可选，可用 HTML 替代） |

### 8.2 复用文件

| 文件 | 说明 |
|------|------|
| `chinese_checkers/game/*.py` | 所有游戏逻辑模块 |

### 8.3 外部依赖

- Brython（通过 CDN 加载）：`https://cdn.jsdelivr.net/npm/brython@3.13.0/brython.min.js`

## 9. 风险与应对

| 风险 | 影响 | 应对措施 |
|------|------|---------|
| Brython 性能不足 | 动画卡顿 | 优化渲染（减少每帧绘制量），必要时降级光效 |
| 中文字体渲染问题 | 文字显示异常 | 使用 CSS 字体回退，Canvas 设置相同字体 |
| Brython 模块导入限制 | 无法导入 game/ 模块 | 使用 `brython_modules.js` 或调整 Python 路径 |
| 移动端触摸支持 | 手机无法操作 | 添加 `touchstart`/`touchend` 事件监听 |

## 10. 后续扩展方向

- 多人在线对战（WebSocket）
- AI 对战（将现有 Python AI 逻辑集成）
- 移动端适配（响应式布局 + 触摸优化）
- 音效和背景音乐
