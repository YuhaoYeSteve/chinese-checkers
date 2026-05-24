# 六角跳棋游戏规格说明

## 项目概述

构建一个基于 Python + Pygame 的六角跳棋（Chinese Checkers）游戏，分三期实现：
- **第一期**：人工对弈功能（2/3/4/6人）
- **第二期**：集成火山引擎 VLM 大模型，提供多模态识别和智能辅助
- **第三期**：AI 扮演人类对手，支持五级难度

## Why

六角跳棋是一款经典的策略棋类游戏，适合人机对弈和AI辅助学习。通过三期迭代，逐步从基础对弈扩展到AI辅助和AI对手，打造一个完整的智能棋类游戏平台。

## What Changes

### 第一期：基础对弈功能
- 六角星形棋盘渲染（科技感视觉风格）
- 支持 2/3/4/6 人对局
- 棋子移动规则（单步移动 + 连跳）
- 回合制管理
- 胜负判定
- 基础UI（菜单、对局设置、游戏状态显示）

### 第二期：VLM 智能辅助
- 集成火山引擎 VLM API
- 棋盘截图 + 自然语言对话窗口
- 预设问题：推荐走法、局势分析、规则解释
- 多模态识别当前棋盘状态

### 第三期：AI 对手
- 五级AI难度：青铜/白银/黄金/白金/巅峰
- AI思考过程可视化

## Impact

- **Affected code**: 完整新建项目
- **Key systems**: 游戏引擎、渲染系统、规则引擎、AI引擎、VLM集成模块

## ADDED Requirements

### Requirement: 棋盘渲染系统
The system SHALL 渲染一个标准的六角星形跳棋棋盘。

#### Scenario: 棋盘显示
- **WHEN** 游戏启动
- **THEN** 显示六角星形棋盘，包含121个点位（6个角各10个棋子位 + 中心区域）
- **AND** 棋盘采用科技感视觉风格（暗色背景、霓虹光效）

### Requirement: 棋子与移动规则
The system SHALL 实现完整的跳棋移动规则。

#### Scenario: 单步移动
- **GIVEN** 当前玩家回合
- **WHEN** 玩家点击己方棋子后点击相邻空位
- **THEN** 棋子移动到目标位置

#### Scenario: 跳跃移动
- **GIVEN** 当前玩家回合
- **WHEN** 玩家点击己方棋子后，存在跨越相邻棋子的合法跳跃路径
- **THEN** 棋子跳跃到目标位置
- **AND** 如果存在连续跳跃可能，允许继续跳跃

#### Scenario: 非法移动拒绝
- **WHEN** 玩家尝试非法移动（非相邻、无跳跃路径、非己方棋子等）
- **THEN** 移动被拒绝，保持原状态

### Requirement: 多玩家支持
The system SHALL 支持 2/3/4/6 人对局。

#### Scenario: 2人对局
- **WHEN** 选择2人对局
- **THEN** 玩家占据对角位置（如北和南）

#### Scenario: 3人对局
- **WHEN** 选择3人对局
- **THEN** 玩家间隔占据角位（如北、东南、西南）

#### Scenario: 4人对局
- **WHEN** 选择4人对局
- **THEN** 两对玩家占据对角

#### Scenario: 6人对局
- **WHEN** 选择6人对局
- **THEN** 6个角位各有一方

### Requirement: 回合管理
The system SHALL 管理玩家回合顺序。

#### Scenario: 正常回合流转
- **WHEN** 一方完成移动
- **THEN** 自动切换到下一玩家的回合
- **AND** 高亮显示当前回合玩家

### Requirement: 胜负判定
The system SHALL 判定游戏胜负。

#### Scenario: 胜利条件
- **WHEN** 一方所有棋子到达对角目标区域
- **THEN** 该玩家获胜
- **AND** 显示胜利画面

#### Scenario: 多玩家排名
- **WHEN** 在3/4/6人对局中有人获胜
- **THEN** 记录完成顺序
- **AND** 全部完成后显示排名

### Requirement: VLM 智能辅助（第二期）
The system SHALL 集成火山引擎 VLM 提供智能辅助。

#### Scenario: 唤起对话窗口
- **WHEN** 玩家点击"AI助手"按钮
- **THEN** 弹出对话窗口

#### Scenario: 自然语言提问
- **GIVEN** 对话窗口已打开
- **WHEN** 玩家输入自然语言问题
- **THEN** 将当前棋盘截图 + 问题发送给 VLM
- **AND** 显示 VLM 的回答

#### Scenario: 预设问题
- **GIVEN** 对话窗口已打开
- **WHEN** 玩家点击预设按钮（如"推荐走法"、"局势分析"）
- **THEN** 自动发送对应提示词 + 棋盘截图给 VLM
- **AND** 显示结构化回答

#### Scenario: 多模态识别
- **WHEN** 向 VLM 发送请求
- **THEN** VLM 能正确识别棋盘状态、棋子位置、当前回合
- **AND** 基于识别结果给出合理建议

### Requirement: AI 对手（第三期）
The system SHALL 提供五级AI对手。

#### Scenario: 青铜级
- **WHEN** 选择青铜难度
- **THEN** AI 随机选择合法移动
- **AND** 偶尔犯明显错误

#### Scenario: 白银级
- **WHEN** 选择白银难度
- **THEN** AI 优先选择能前进的移动
- **AND** 基本不犯规则错误

#### Scenario: 黄金级
- **WHEN** 选择黄金难度
- **THEN** AI 使用启发式评估函数
- **AND** 能进行简单的多步规划

#### Scenario: 白金级
- **WHEN** 选择白金难度
- **THEN** AI 使用 Minimax + Alpha-Beta 剪枝
- **AND** 搜索深度足够应对有经验玩家

#### Scenario: 巅峰级
- **WHEN** 选择巅峰难度
- **THEN** AI 使用深度搜索 + 高级评估函数
- **AND** 几乎不可战胜

## 技术规格

### 技术栈
- **语言**: Python 3.8+
- **图形库**: Pygame 2.x
- **HTTP客户端**: requests（VLM API调用）
- **配置管理**: 环境变量 / 配置文件

### VLM API 配置
- **Base URL**: https://ark.cn-beijing.volces.com/api/v3/responses
- **Model**: ep-20260522142810-lzpk2
- **API Key**: 2827cdd3-6bdd-4da9-8f3c-ef3fabf3d9c3

### 项目结构
```
chinese_checkers/
├── main.py                 # 游戏入口
├── config.py               # 配置管理
├── game/
│   ├── __init__.py
│   ├── board.py            # 棋盘数据模型
│   ├── piece.py            # 棋子定义
│   ├── player.py           # 玩家管理
│   ├── rules.py            # 规则引擎
│   └── state.py            # 游戏状态管理
├── ai/
│   ├── __init__.py
│   ├── engine.py           # AI引擎基类
│   ├── levels.py           # 各级AI实现
│   └── evaluator.py        # 局面评估函数
├── vlm/
│   ├── __init__.py
│   ├── client.py           # VLM API客户端
│   ├── prompts.py          # 预设提示词
│   └── chat_window.py      # 对话窗口UI
├── ui/
│   ├── __init__.py
│   ├── renderer.py         # 渲染器
│   ├── menu.py             # 菜单系统
│   ├── game_screen.py      # 游戏主画面
│   └── components.py       # UI组件
├── assets/
│   ├── sounds/             # 音效
│   └── fonts/              # 字体
└── tests/                  # 测试
```

### 视觉规格
- **背景色**: #0a0a1a（深蓝黑）
- **棋盘线**: #00ffff（青色霓虹）
- **玩家颜色**:
  - 玩家1: #ff0040（红）
  - 玩家2: #00ff80（绿）
  - 玩家3: #ffff00（黄）
  - 玩家4: #ff00ff（紫）
  - 玩家5: #00ffff（青）
  - 玩家6: #ff8000（橙）
- **选中高亮**: #ffffff（白色脉冲）
- **可移动位置**: #00ff00（绿色闪烁）
- **字体**: 科技感无衬线字体
