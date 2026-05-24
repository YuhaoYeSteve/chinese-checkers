"""
UI 组件

按钮、文字渲染等通用UI组件。
"""

import pygame
from typing import Tuple, Callable, Optional

# 科技感配色
BG_COLOR = (10, 10, 26)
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
