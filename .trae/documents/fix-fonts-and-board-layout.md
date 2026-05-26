# 修复中文乱码和棋盘布局问题

## 问题描述

1. **中文乱码**：菜单和游戏中的中文文字显示为乱码（方块或问号）
2. **棋子初始位置**：棋盘上的棋子初始布局可能不正确

## 诊断结果

### 字体问题
- 当前代码使用 `pygame.font.SysFont("microsoftyahei", ...)` 加载字体
- "microsoftyahei" 是 Windows 字体，macOS 上没有
- 系统可用中文字体：PingFang SC、STHeiti、Heiti SC、Arial Unicode MS、Hiragino Sans GB
- **方案**：使用字体回退机制，尝试多个字体，确保至少一个可用

### 棋子位置问题
- 需要进一步诊断：可能是轴向坐标到屏幕坐标的转换公式有误
- 当前使用尖顶六边形（pointy-top）布局公式：
  - `x = size * (sqrt(3) * q + sqrt(3)/2 * r)`
  - `y = size * (3/2 * r)`
- 六角跳棋标准棋盘是平顶六边形（flat-top）布局，可能需要调整
- 也可能是三角形区域的坐标定义与渲染坐标系不匹配

## 修复方案

### 任务 1：修复字体加载（使用回退机制）

**文件**：`chinese_checkers/ui/components.py`

修改所有 `pygame.font.SysFont("microsoftyahei", ...)` 调用，改为尝试多个字体：

```python
_CHINESE_FONTS = ["PingFang SC", "STHeiti", "Heiti SC", "Arial Unicode MS", "Hiragino Sans GB"]

def _get_font(size: int) -> pygame.font.Font:
    for name in _CHINESE_FONTS:
        font = pygame.font.SysFont(name, size)
        if font:
            return font
    return pygame.font.Font(None, size)
```

### 任务 2：诊断并修复棋子位置

**步骤**：
1. 创建一个诊断脚本，打印所有棋子的轴向坐标和对应的屏幕像素坐标
2. 运行游戏截图，对比实际布局和预期布局
3. 根据诊断结果调整 `_axial_to_pixel` 转换公式或三角形区域坐标

**可能的方向**：
- 如果北角棋子画到了屏幕下方 → y轴方向反了
- 如果棋子整体旋转了90度 → 需要切换 pointy-top 和 flat-top 公式
- 如果棋子间距不对 → cell_size 或公式系数需要调整

### 任务 3：验证修复

- 运行游戏，确认中文正常显示
- 确认2/3/4/6人局的棋子初始位置都正确
- 运行所有测试确保没有回归
