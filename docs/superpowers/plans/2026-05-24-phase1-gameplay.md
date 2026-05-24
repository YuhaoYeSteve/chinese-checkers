# 六角跳棋第一期实现计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development

**Goal:** 完成六角跳棋第一期基础对弈功能，使游戏可运行（规则引擎、游戏状态、渲染、UI、主循环）

**Architecture:** 基于已有的 Board/Piece/Player 模型，新增 Rules 规则引擎（BFS找可达位置）、GameState 状态管理、Pygame 渲染系统（科技感风格）、菜单/游戏UI、主循环。保持模块化，每个子系统独立可测。

**Tech Stack:** Python 3.8+, Pygame 2.x

---

## 文件结构

| 文件 | 职责 |
|------|------|
| `chinese_checkers/game/rules.py` | 规则引擎：走法合法性检查、BFS连续跳跃、胜负判定 |
| `chinese_checkers/game/state.py` | 游戏状态：回合管理、玩家列表、历史记录、游戏初始化 |
| `chinese_checkers/ui/renderer.py` | 渲染器：棋盘六边形网格、棋子霓虹光效、高亮提示 |
| `chinese_checkers/ui/menu.py` | 菜单系统：主菜单、玩家数量选择 |
| `chinese_checkers/ui/game_screen.py` | 游戏主画面：HUD、回合显示、胜利画面 |
| `chinese_checkers/ui/components.py` | UI组件：按钮、文字渲染辅助 |
| `chinese_checkers/main.py` | 游戏入口：初始化Pygame、事件分发、主循环 |
| `requirements.txt` | 依赖：pygame |
| `tests/test_rules.py` | 规则引擎测试 |
| `tests/test_state.py` | 游戏状态测试 |

---

## Task 1: 规则引擎 (rules.py)

**Files:**
- Create: `chinese_checkers/game/rules.py`
- Test: `tests/test_rules.py`

**Context:** 基于已有的 Board 类。需要实现：1) 单步移动合法性；2) BFS查找所有可达位置（含连续跳跃）；3) 胜负判定辅助。

- [ ] **Step 1: 编写测试**

```python
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from chinese_checkers.game import Board, Piece, Player, PLAYER_COLORS
from chinese_checkers.game.rules import Rules

def test_single_step_moves():
    board = Board()
    rules = Rules(board)
    # 中心点(0,0)的6个邻居都为空时应可移动
    moves = rules.get_single_step_moves((0, 0), set())
    assert len(moves) == 6, f"中心点应有6个单步移动，实际{len(moves)}"
    # 如果邻居被占据，则不能移动到那里
    occupied = {(1, 0)}
    moves = rules.get_single_step_moves((0, 0), occupied)
    assert (1, 0) not in moves
    print("单步移动测试通过")

def test_jump_moves():
    board = Board()
    rules = Rules(board)
    # (0,0) -> (0,1)有棋子 -> 可跳到(0,2)
    occupied = {(0, 1)}
    jumps = rules.get_jump_moves((0, 0), occupied)
    assert (0, 2) in jumps, f"应能跳到(0,2)，实际{jumps}"
    print("跳跃移动测试通过")

def test_all_reachable_with_chained_jumps():
    board = Board()
    rules = Rules(board)
    # 设置一个可以连跳的场景
    # (0,0) -> (0,1)有棋子 -> 跳到(0,2)
    # (0,3)有棋子 -> 从(0,2)可跳到(0,4)
    occupied = {(0, 1), (0, 3)}
    reachable = rules.get_all_reachable((0, 0), occupied)
    assert (0, 2) in reachable, "应能到达(0,2)"
    assert (0, 4) in reachable, "应能连跳到(0,4)"
    print(f"可达位置: {reachable}")
    print("连续跳跃测试通过")

def test_is_valid_move():
    board = Board()
    rules = Rules(board)
    occupied = set()
    # 单步移动合法
    assert rules.is_valid_move((0, 0), (1, 0), occupied) == True
    # 非法移动（不相邻）
    assert rules.is_valid_move((0, 0), (2, 0), occupied) == False
    print("移动合法性测试通过")

if __name__ == "__main__":
    test_single_step_moves()
    test_jump_moves()
    test_all_reachable_with_chained_jumps()
    test_is_valid_move()
    print("=" * 40)
    print("Rules 测试全部通过!")
```

- [ ] **Step 2: 运行测试确认失败**

Run: `python3 tests/test_rules.py`
Expected: FAIL - `ModuleNotFoundError: No module named 'chinese_checkers.game.rules'`

- [ ] **Step 3: 实现 Rules 类**

```python
"""
六角跳棋规则引擎

负责：
- 单步移动合法性检查
- 跳跃移动检测（含连续跳跃，BFS）
- 所有可达位置计算
- 移动合法性综合判断
"""

from typing import Set, Tuple, List, Dict
from .board import Board, DIRECTIONS, Position


class Rules:
    """
    跳棋规则引擎

    基于 Board 提供走法规则判断。
    """

    def __init__(self, board: Board):
        """
        初始化规则引擎

        Args:
            board: 棋盘实例
        """
        self._board = board

    @property
    def board(self) -> Board:
        """关联的棋盘实例"""
        return self._board

    def get_single_step_moves(self, pos: Position, occupied: Set[Position]) -> List[Position]:
        """
        获取从指定位置可以单步移动到的所有位置

        单步移动：移动到相邻的6个方向中的空位。

        Args:
            pos: 起始位置
            occupied: 当前被占据的位置集合

        Returns:
            可单步移动到达的位置列表
        """
        neighbors = self._board.get_neighbors(pos)
        return [n for n in neighbors if n not in occupied]

    def get_jump_moves(self, pos: Position, occupied: Set[Position]) -> List[Position]:
        """
        获取从指定位置可以一步跳跃到达的所有位置

        跳跃规则：沿6个方向，相邻位置有棋子，再下一格为空位且在棋盘内。

        Args:
            pos: 起始位置
            occupied: 当前被占据的位置集合

        Returns:
            可一步跳跃到达的位置列表
        """
        return self._board.get_jump_destinations(pos, occupied)

    def get_all_reachable(self, pos: Position, occupied: Set[Position]) -> Set[Position]:
        """
        使用BFS获取从指定位置可以到达的所有位置（含连续跳跃）

        注意：起始位置本身不在返回结果中。

        Args:
            pos: 起始位置
            occupied: 当前被占据的位置集合（起始位置不应在occupied中）

        Returns:
            所有可达位置集合
        """
        reachable: Set[Position] = set()
        # BFS队列，存储通过跳跃到达的位置
        queue: List[Position] = [pos]
        visited: Set[Position] = {pos}

        while queue:
            current = queue.pop(0)
            # 获取从current可以跳跃到达的位置
            jumps = self._board.get_jump_destinations(current, occupied)
            for dest in jumps:
                if dest not in visited:
                    visited.add(dest)
                    reachable.add(dest)
                    queue.append(dest)

        return reachable

    def get_all_valid_moves(self, pos: Position, occupied: Set[Position]) -> Set[Position]:
        """
        获取从指定位置的所有合法移动位置（单步 + 跳跃/连跳）

        规则：如果存在跳跃/连跳可达的位置，则只能跳跃（不能单步）。
              如果没有跳跃可达的位置，则可以单步移动。

        Args:
            pos: 起始位置
            occupied: 当前被占据的位置集合

        Returns:
            所有合法目标位置集合
        """
        jump_reachable = self.get_all_reachable(pos, occupied)
        if jump_reachable:
            return jump_reachable
        # 没有跳跃可走时，可以单步移动
        return set(self.get_single_step_moves(pos, occupied))

    def is_valid_move(self, from_pos: Position, to_pos: Position, occupied: Set[Position]) -> bool:
        """
        判断从 from_pos 到 to_pos 是否为合法移动

        Args:
            from_pos: 起始位置
            to_pos: 目标位置
            occupied: 当前被占据的位置集合

        Returns:
            True 如果移动合法
        """
        if to_pos in occupied:
            return False
        if not self._board.is_valid_pos(to_pos):
            return False

        valid_moves = self.get_all_valid_moves(from_pos, occupied)
        return to_pos in valid_moves

    def has_any_valid_move(self, pos: Position, occupied: Set[Position]) -> bool:
        """
        判断指定位置是否有任何合法移动

        Args:
            pos: 起始位置
            occupied: 当前被占据的位置集合

        Returns:
            True 如果存在合法移动
        """
        return len(self.get_all_valid_moves(pos, occupied)) > 0
```

- [ ] **Step 4: 运行测试确认通过**

Run: `python3 tests/test_rules.py`
Expected: 所有测试通过

- [ ] **Step 5: Commit**

```bash
git add chinese_checkers/game/rules.py tests/test_rules.py
git commit -m "feat: add rules engine with BFS chained jumps"
```

---

## Task 2: 游戏状态管理 (state.py)

**Files:**
- Create: `chinese_checkers/game/state.py`
- Modify: `chinese_checkers/game/__init__.py`
- Test: `tests/test_state.py`

**Context:** 基于 Board, Piece, Player, Rules。管理完整的游戏状态：初始化对局、回合切换、移动执行、胜负判定、历史记录。

- [ ] **Step 1: 编写测试**

```python
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from chinese_checkers.game.state import GameState
from chinese_checkers.game import PLAYER_COLORS

def test_init_2players():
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
    gs = GameState(player_count=2)
    assert gs.current_player_id == 0
    gs.next_turn()
    assert gs.current_player_id == 1
    gs.next_turn()
    assert gs.current_player_id == 0
    print("回合切换测试通过")

def test_occupied_positions():
    gs = GameState(player_count=2)
    occupied = gs.get_occupied_positions()
    assert len(occupied) == 20  # 2人 * 10棋子
    print(f"被占据位置数: {len(occupied)}")
    print("占据位置测试通过")

def test_get_piece_at():
    gs = GameState(player_count=2)
    # 玩家0的起始位置应有棋子
    from chinese_checkers.game import Board
    start_pos = list(Board.get_start_positions(2, 0))[0]
    piece = gs.get_piece_at(start_pos)
    assert piece is not None
    assert piece.player_id == 0
    print("获取棋子测试通过")

def test_move_piece():
    gs = GameState(player_count=2)
    # 找一个可以单步移动的棋子
    from chinese_checkers.game import Board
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
    gs = GameState(player_count=2)
    from chinese_checkers.game import Board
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
```

- [ ] **Step 2: 运行测试确认失败**

Run: `python3 tests/test_state.py`
Expected: FAIL - `No module named 'chinese_checkers.game.state'`

- [ ] **Step 3: 实现 GameState 类**

```python
"""
六角跳棋游戏状态管理

负责：
- 游戏初始化（根据玩家数量创建棋盘、玩家、棋子）
- 回合管理
- 移动执行
- 胜负判定
- 历史记录
"""

from typing import List, Set, Tuple, Optional, Dict, Any
from .board import Board, Position
from .piece import Piece
from .player import Player, PLAYER_COLORS
from .rules import Rules


class GameState:
    """
    游戏状态管理类

    管理完整的游戏状态，包括棋盘、玩家、回合、历史记录等。
    """

    def __init__(self, player_count: int = 2):
        """
        初始化游戏状态

        Args:
            player_count: 玩家数量（2/3/4/6）
        """
        if player_count not in (2, 3, 4, 6):
            raise ValueError(f"不支持 {player_count} 人对局，仅支持 2/3/4/6 人")

        self._player_count: int = player_count
        self._board: Board = Board()
        self._rules: Rules = Rules(self._board)
        self._players: List[Player] = []
        self._current_player_id: int = 0
        self._game_over: bool = False
        self._winners: List[int] = []
        self._move_history: List[Dict[str, Any]] = []

        self._init_players()

    def _init_players(self) -> None:
        """初始化所有玩家及其棋子"""
        for i in range(self._player_count):
            color = PLAYER_COLORS[i]
            player = Player(i, color, f"玩家 {i + 1}")
            start_positions = Board.get_start_positions(self._player_count, i)
            for pos in start_positions:
                piece = Piece(pos, i, color)
                player.add_piece(piece)
            self._players.append(player)

    # --- Properties ---

    @property
    def player_count(self) -> int:
        """玩家数量"""
        return self._player_count

    @property
    def players(self) -> List[Player]:
        """所有玩家列表"""
        return self._players.copy()

    @property
    def board(self) -> Board:
        """棋盘实例"""
        return self._board

    @property
    def rules(self) -> Rules:
        """规则引擎实例"""
        return self._rules

    @property
    def current_player_id(self) -> int:
        """当前回合玩家ID"""
        return self._current_player_id

    @property
    def current_player(self) -> Player:
        """当前回合玩家"""
        return self._players[self._current_player_id]

    @property
    def game_over(self) -> bool:
        """游戏是否结束"""
        return self._game_over

    @property
    def winners(self) -> List[int]:
        """获胜玩家ID列表（按完成顺序）"""
        return self._winners.copy()

    @property
    def move_history(self) -> List[Dict[str, Any]]:
        """移动历史记录"""
        return self._move_history.copy()

    # --- 位置查询 ---

    def get_occupied_positions(self) -> Set[Position]:
        """获取所有被占据的位置集合"""
        occupied: Set[Position] = set()
        for player in self._players:
            for piece in player.pieces:
                occupied.add(piece.position)
        return occupied

    def get_piece_at(self, pos: Position) -> Optional[Piece]:
        """
        获取指定位置上的棋子

        Args:
            pos: 棋盘位置

        Returns:
            该位置上的棋子，如果没有则返回 None
        """
        for player in self._players:
            piece = player.get_piece_at(pos)
            if piece is not None:
                return piece
        return None

    def get_player_pieces(self, player_id: int) -> List[Piece]:
        """获取指定玩家的所有棋子"""
        return self._players[player_id].pieces

    # --- 移动相关 ---

    def get_valid_moves_for_piece(self, piece: Piece) -> Set[Position]:
        """
        获取指定棋子的所有合法移动位置

        Args:
            piece: 棋子

        Returns:
            合法目标位置集合
        """
        occupied = self.get_occupied_positions()
        # 移动时目标位置不能是当前棋子所在位置
        occupied.discard(piece.position)
        return self._rules.get_all_valid_moves(piece.position, occupied)

    def is_valid_move(self, piece: Piece, target: Position) -> bool:
        """
        判断移动是否合法

        Args:
            piece: 要移动的棋子
            target: 目标位置

        Returns:
            True 如果移动合法
        """
        if piece.player_id != self._current_player_id:
            return False
        occupied = self.get_occupied_positions()
        occupied.discard(piece.position)
        return self._rules.is_valid_move(piece.position, target, occupied)

    def move_piece(self, piece: Piece, target: Position) -> bool:
        """
        执行棋子移动

        Args:
            piece: 要移动的棋子
            target: 目标位置

        Returns:
            True 如果移动成功
        """
        if not self.is_valid_move(piece, target):
            return False

        from_pos = piece.position
        piece.move_to(target)

        # 记录历史
        self._move_history.append({
            'player_id': piece.player_id,
            'from': from_pos,
            'to': target,
            'piece': piece,
        })

        # 检查当前玩家是否获胜
        self._check_win(piece.player_id)

        return True

    def next_turn(self) -> None:
        """切换到下一玩家的回合"""
        if self._game_over:
            return

        # 找到下一个未获胜的玩家
        for _ in range(self._player_count):
            self._current_player_id = (self._current_player_id + 1) % self._player_count
            if self._current_player_id not in self._winners:
                break

        # 检查是否所有玩家都已获胜（只剩一个时也算结束）
        if len(self._winners) >= max(1, self._player_count - 1):
            self._game_over = True

    # --- 胜负判定 ---

    def _check_win(self, player_id: int) -> None:
        """检查指定玩家是否获胜"""
        if player_id in self._winners:
            return
        player = self._players[player_id]
        target_positions = Board.get_target_positions(self._player_count, player_id)
        if player.has_won(target_positions):
            self._winners.append(player_id)
            if len(self._winners) >= max(1, self._player_count - 1):
                self._game_over = True

    def has_player_won(self, player_id: int) -> bool:
        """检查指定玩家是否已经获胜"""
        return player_id in self._winners

    # --- 重置 ---

    def reset(self) -> None:
        """重置游戏状态"""
        self._current_player_id = 0
        self._game_over = False
        self._winners = []
        self._move_history = []
        self._players = []
        self._init_players()

    def __repr__(self) -> str:
        return f"GameState(players={self._player_count}, current={self._current_player_id}, over={self._game_over})"
```

- [ ] **Step 4: 修改 `chinese_checkers/game/__init__.py` 导出 GameState 和 Rules**

```python
from .board import Board
from .piece import Piece
from .player import Player, PLAYER_COLORS
from .rules import Rules
from .state import GameState

__all__ = ["Board", "Piece", "Player", "PLAYER_COLORS", "Rules", "GameState"]
```

- [ ] **Step 5: 运行测试确认通过**

Run: `python3 tests/test_state.py`
Expected: 所有测试通过

- [ ] **Step 6: Commit**

```bash
git add chinese_checkers/game/state.py chinese_checkers/game/__init__.py tests/test_state.py
git commit -m "feat: add game state management with turn rotation and win detection"
```

---

## Task 3: 渲染系统 (renderer.py)

**Files:**
- Create: `chinese_checkers/ui/renderer.py`
- Create: `chinese_checkers/ui/__init__.py`

**Context:** 使用 Pygame 渲染六角星形棋盘。将轴向坐标 (q, r) 转换为屏幕像素坐标。科技感风格：暗色背景、霓虹光效。

- [ ] **Step 1: 实现 Renderer 类**

```python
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
```

- [ ] **Step 2: 创建 `chinese_checkers/ui/__init__.py`**

```python
from .renderer import Renderer

__all__ = ["Renderer"]
```

- [ ] **Step 3: Commit**

```bash
git add chinese_checkers/ui/
git commit -m "feat: add pygame renderer with neon glow effects"
```

---

## Task 4: UI 组件和菜单 (components.py, menu.py)

**Files:**
- Create: `chinese_checkers/ui/components.py`
- Create: `chinese_checkers/ui/menu.py`

**Context:** 按钮组件、主菜单（开始游戏、退出）、玩家数量选择界面。

- [ ] **Step 1: 实现 components.py**

```python
"""
UI 组件

按钮、文字渲染等通用UI组件。
"""

import pygame
from typing import Tuple, Callable, Optional

# 科技感配色
BUTTON_BG = (20, 30, 60)
BUTTON_HOVER = (40, 60, 120)
BUTTON_BORDER = (0, 200, 255)
TEXT_COLOR = (220, 220, 220)
TITLE_COLOR = (0, 255, 255)


class Button:
    """霓虹风格按钮"""

    def __init__(self, rect: pygame.Rect, text: str,
                 callback: Optional[Callable[[], None]] = None,
                 font_size: int = 28):
        self.rect = rect
        self.text = text
        self.callback = callback
        self.font = pygame.font.SysFont("microsoftyahei", font_size)
        if self.font is None:
            self.font = pygame.font.Font(None, font_size)
        self.hovered = False

    def draw(self, screen: pygame.Surface) -> None:
        color = BUTTON_HOVER if self.hovered else BUTTON_BG
        pygame.draw.rect(screen, color, self.rect, border_radius=8)
        pygame.draw.rect(screen, BUTTON_BORDER, self.rect, width=2, border_radius=8)

        text_surface = self.font.render(self.text, True, TEXT_COLOR)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def handle_event(self, event: pygame.event.Event) -> bool:
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos) and self.callback:
                self.callback()
                return True
        return False


def draw_text(screen: pygame.Surface, text: str, pos: Tuple[int, int],
              color: Tuple[int, int, int] = TEXT_COLOR,
              font_size: int = 24, center: bool = False) -> pygame.Rect:
    """绘制文字"""
    font = pygame.font.SysFont("microsoftyahei", font_size)
    if font is None:
        font = pygame.font.Font(None, font_size)
    surface = font.render(text, True, color)
    rect = surface.get_rect()
    if center:
        rect.center = pos
    else:
        rect.topleft = pos
    screen.blit(surface, rect)
    return rect


def draw_title(screen: pygame.Surface, text: str, pos: Tuple[int, int],
               font_size: int = 48) -> pygame.Rect:
    """绘制标题文字（带霓虹效果）"""
    font = pygame.font.SysFont("microsoftyahei", font_size)
    if font is None:
        font = pygame.font.Font(None, font_size)

    # 发光效果
    for offset in range(4, 0, -1):
        alpha = max(20, 80 - offset * 15)
        glow_surface = font.render(text, True, (0, 255, 255))
        glow_surface.set_alpha(alpha)
        glow_rect = glow_surface.get_rect(center=(pos[0], pos[1] + offset))
        screen.blit(glow_surface, glow_rect)

    surface = font.render(text, True, TITLE_COLOR)
    rect = surface.get_rect(center=pos)
    screen.blit(surface, rect)
    return rect
```

- [ ] **Step 2: 实现 menu.py**

```python
"""
菜单系统

主菜单和玩家数量选择界面。
"""

import pygame
from typing import Optional, Callable
from .components import Button, draw_title, draw_text, BG_COLOR


class MainMenu:
    """主菜单"""

    def __init__(self, screen: pygame.Surface,
                 on_start: Callable[[], None],
                 on_quit: Callable[[], None]):
        self.screen = screen
        self.on_start = on_start
        self.on_quit = on_quit

        w, h = screen.get_size()
        btn_w, btn_h = 200, 50
        center_x = w // 2 - btn_w // 2

        self.buttons = [
            Button(pygame.Rect(center_x, h // 2 - 30, btn_w, btn_h), "开始游戏", on_start),
            Button(pygame.Rect(center_x, h // 2 + 50, btn_w, btn_h), "退出", on_quit),
        ]

    def draw(self) -> None:
        self.screen.fill(BG_COLOR)
        w, h = self.screen.get_size()
        draw_title(self.screen, "六角跳棋", (w // 2, h // 3))
        draw_text(self.screen, "Chinese Checkers", (w // 2, h // 3 + 40),
                  color=(150, 150, 150), font_size=20, center=True)
        for btn in self.buttons:
            btn.draw(self.screen)

    def handle_event(self, event: pygame.event.Event) -> None:
        for btn in self.buttons:
            btn.handle_event(event)


class PlayerSelectMenu:
    """玩家数量选择菜单"""

    def __init__(self, screen: pygame.Surface,
                 on_select: Callable[[int], None],
                 on_back: Callable[[], None]):
        self.screen = screen
        self.on_select = on_select
        self.on_back = on_back

        w, h = screen.get_size()
        btn_w, btn_h = 160, 50
        options = [2, 3, 4, 6]
        start_y = h // 2 - 80
        gap = 70

        self.buttons = []
        for i, count in enumerate(options):
            rect = pygame.Rect(w // 2 - btn_w // 2, start_y + i * gap, btn_w, btn_h)
            self.buttons.append(
                Button(rect, f"{count} 人对局", lambda c=count: on_select(c))
            )

        self.back_button = Button(
            pygame.Rect(w // 2 - btn_w // 2, start_y + len(options) * gap + 20, btn_w, btn_h),
            "返回", on_back
        )

    def draw(self) -> None:
        self.screen.fill(BG_COLOR)
        w, h = self.screen.get_size()
        draw_title(self.screen, "选择对局人数", (w // 2, h // 4))
        for btn in self.buttons:
            btn.draw(self.screen)
        self.back_button.draw(self.screen)

    def handle_event(self, event: pygame.event.Event) -> None:
        for btn in self.buttons:
            btn.handle_event(event)
        self.back_button.handle_event(event)
```

- [ ] **Step 3: Commit**

```bash
git add chinese_checkers/ui/components.py chinese_checkers/ui/menu.py
git commit -m "feat: add menu system with neon-styled buttons"
```

---

## Task 5: 游戏主画面 (game_screen.py)

**Files:**
- Create: `chinese_checkers/ui/game_screen.py`
- Modify: `chinese_checkers/ui/__init__.py`

**Context:** 整合 Renderer 和 GameState，处理游戏内的点击交互（选棋、移动）。

- [ ] **Step 1: 实现 game_screen.py**

```python
"""
游戏主画面

管理游戏内的所有交互和渲染。
"""

import pygame
from typing import Optional, Set
from chinese_checkers.game import GameState, Piece, Position
from .renderer import Renderer
from .components import draw_text, BG_COLOR


class GameScreen:
    """游戏主画面"""

    def __init__(self, screen: pygame.Surface, game_state: GameState,
                 on_quit_to_menu: Optional[callable] = None):
        self.screen = screen
        self.game_state = game_state
        self.renderer = Renderer(screen, game_state.board)
        self.on_quit_to_menu = on_quit_to_menu

        self.selected_piece: Optional[Piece] = None
        self.valid_moves: Set[Position] = set()

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self._handle_click(event.pos)
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE and self.on_quit_to_menu:
                self.on_quit_to_menu()

    def _handle_click(self, pos: Tuple[int, int]) -> None:
        """处理鼠标点击"""
        if self.game_state.game_over:
            return

        clicked_pos = self.renderer.get_position_at_pixel(pos)
        if clicked_pos is None:
            # 点击空白处，取消选择
            self.selected_piece = None
            self.valid_moves = set()
            return

        # 检查是否点击了可移动位置
        if self.selected_piece and clicked_pos in self.valid_moves:
            # 执行移动
            if self.game_state.move_piece(self.selected_piece, clicked_pos):
                self.selected_piece = None
                self.valid_moves = set()
                self.game_state.next_turn()
            return

        # 检查是否点击了当前玩家的棋子
        piece = self.game_state.get_piece_at(clicked_pos)
        if piece and piece.player_id == self.game_state.current_player_id:
            self.selected_piece = piece
            self.valid_moves = self.game_state.get_valid_moves_for_piece(piece)
        else:
            self.selected_piece = None
            self.valid_moves = set()

    def update(self, dt: float) -> None:
        """更新动画"""
        self.renderer.update_time(dt)

    def draw(self) -> None:
        """渲染游戏画面"""
        self.renderer.render(self.game_state, self.selected_piece, self.valid_moves)

        # 绘制操作提示
        if not self.game_state.game_over:
            draw_text(self.screen, "点击棋子选择，再点击目标位置移动",
                      (20, self.screen.get_height() - 40),
                      color=(150, 150, 150), font_size=18)
            draw_text(self.screen, "ESC 返回菜单",
                      (self.screen.get_width() - 150, self.screen.get_height() - 40),
                      color=(150, 150, 150), font_size=18)
        else:
            # 游戏结束提示
            w = self.screen.get_width()
            h = self.screen.get_height()
            overlay = pygame.Surface((w, h), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            self.screen.blit(overlay, (0, 0))

            winners = self.game_state.winners
            if winners:
                text = f"玩家 {winners[0] + 1} 获胜!"
            else:
                text = "游戏结束!"
            draw_text(self.screen, text, (w // 2, h // 2 - 30),
                      color=(255, 215, 0), font_size=48, center=True)
            draw_text(self.screen, "点击任意处返回菜单", (w // 2, h // 2 + 30),
                      color=(200, 200, 200), font_size=24, center=True)
```

- [ ] **Step 2: 修改 `chinese_checkers/ui/__init__.py`**

```python
from .renderer import Renderer
from .menu import MainMenu, PlayerSelectMenu
from .game_screen import GameScreen
from .components import Button, draw_text, draw_title

__all__ = ["Renderer", "MainMenu", "PlayerSelectMenu", "GameScreen",
           "Button", "draw_text", "draw_title"]
```

- [ ] **Step 3: Commit**

```bash
git add chinese_checkers/ui/game_screen.py chinese_checkers/ui/__init__.py
git commit -m "feat: add game screen with click-to-move interaction"
```

---

## Task 6: 主程序入口 (main.py + requirements.txt)

**Files:**
- Create: `chinese_checkers/main.py`
- Create: `requirements.txt`

**Context:** Pygame 初始化、游戏循环、场景切换（菜单 -> 玩家选择 -> 游戏）。

- [ ] **Step 1: 创建 requirements.txt**

```
pygame>=2.5.0
```

- [ ] **Step 2: 实现 main.py**

```python
#!/usr/bin/env python3
"""
六角跳棋 - 游戏入口

基于 Pygame 的六角跳棋游戏。
"""

import sys
import pygame
from chinese_checkers.game import GameState
from chinese_checkers.ui import MainMenu, PlayerSelectMenu, GameScreen

# 窗口设置
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 700
FPS = 60

# 游戏场景
SCENE_MENU = "menu"
SCENE_PLAYER_SELECT = "player_select"
SCENE_GAME = "game"


class Game:
    """游戏主类"""

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("六角跳棋 - Chinese Checkers")
        self.clock = pygame.time.Clock()
        self.running = True
        self.scene = SCENE_MENU
        self.game_state: Optional[GameState] = None

        # 初始化菜单
        self.main_menu = MainMenu(
            self.screen,
            on_start=self._goto_player_select,
            on_quit=self._quit
        )
        self.player_select_menu: Optional[PlayerSelectMenu] = None
        self.game_screen: Optional[GameScreen] = None

    def _goto_menu(self) -> None:
        self.scene = SCENE_MENU
        self.game_screen = None
        self.game_state = None

    def _goto_player_select(self) -> None:
        self.scene = SCENE_PLAYER_SELECT
        self.player_select_menu = PlayerSelectMenu(
            self.screen,
            on_select=self._start_game,
            on_back=self._goto_menu
        )

    def _start_game(self, player_count: int) -> None:
        self.game_state = GameState(player_count=player_count)
        self.game_screen = GameScreen(
            self.screen,
            self.game_state,
            on_quit_to_menu=self._goto_menu
        )
        self.scene = SCENE_GAME

    def _quit(self) -> None:
        self.running = False

    def run(self) -> None:
        """游戏主循环"""
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0

            # 事件处理
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    continue

                if self.scene == SCENE_MENU:
                    self.main_menu.handle_event(event)
                elif self.scene == SCENE_PLAYER_SELECT and self.player_select_menu:
                    self.player_select_menu.handle_event(event)
                elif self.scene == SCENE_GAME and self.game_screen:
                    self.game_screen.handle_event(event)
                    # 游戏结束后点击返回菜单
                    if (self.game_screen.game_state.game_over and
                        event.type == pygame.MOUSEBUTTONDOWN):
                        self._goto_menu()

            # 更新
            if self.scene == SCENE_GAME and self.game_screen:
                self.game_screen.update(dt)

            # 渲染
            if self.scene == SCENE_MENU:
                self.main_menu.draw()
            elif self.scene == SCENE_PLAYER_SELECT and self.player_select_menu:
                self.player_select_menu.draw()
            elif self.scene == SCENE_GAME and self.game_screen:
                self.game_screen.draw()

            pygame.display.flip()

        pygame.quit()
        sys.exit()


def main():
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
```

- [ ] **Step 3: 安装依赖并测试运行**

Run:
```bash
pip3 install -r requirements.txt
python3 chinese_checkers/main.py
```

Expected: 游戏窗口打开，显示主菜单

- [ ] **Step 4: Commit**

```bash
git add chinese_checkers/main.py requirements.txt
git commit -m "feat: add main entry point with pygame game loop"
```

---

## 自审检查

**1. Spec coverage:**
- ✅ 棋盘渲染系统 (Task 3) - 六角星形、121点位、科技感风格
- ✅ 棋子与移动规则 (Task 1) - 单步移动、跳跃、连续跳跃
- ✅ 多玩家支持 (Task 2) - 2/3/4/6人布局
- ✅ 回合管理 (Task 2) - 自动切换、高亮
- ✅ 胜负判定 (Task 2) - 到达目标区域
- ✅ UI系统 (Task 4, 5) - 菜单、设置、HUD、胜利画面
- ✅ 主程序 (Task 6) - 入口、事件处理、游戏循环

**2. Placeholder scan:** 无 TBD/TODO/"implement later"。

**3. Type consistency:** Board.get_start_positions/get_target_positions 静态方法签名一致；Position = Tuple[int, int] 在各文件一致使用。
