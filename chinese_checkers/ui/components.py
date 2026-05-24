import pygame
from typing import Tuple, Callable, Optional
from ..config import (
    COLOR_BUTTON, COLOR_BUTTON_HOVER, COLOR_TEXT, COLOR_BORDER,
    COLOR_BG, COLOR_ACCENT
)


class Button:
    def __init__(self, x: int, y: int, width: int, height: int, text: str,
                 font: pygame.font.Font, callback: Callable = None,
                 color: Tuple[int, int, int] = None,
                 hover_color: Tuple[int, int, int] = None,
                 text_color: Tuple[int, int, int] = None):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.callback = callback
        self.color = color or COLOR_BUTTON
        self.hover_color = hover_color or COLOR_BUTTON_HOVER
        self.text_color = text_color or COLOR_TEXT
        self.hovered = False
        self.visible = True

    def draw(self, screen: pygame.Surface):
        if not self.visible:
            return
        color = self.hover_color if self.hovered else self.color
        pygame.draw.rect(screen, color, self.rect, border_radius=8)
        pygame.draw.rect(screen, COLOR_BORDER, self.rect, 2, border_radius=8)

        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def handle_event(self, event: pygame.event.Event) -> bool:
        if not self.visible:
            return False
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.hovered and self.callback:
                self.callback()
                return True
        return False


class Label:
    def __init__(self, x: int, y: int, text: str, font: pygame.font.Font,
                 color: Tuple[int, int, int] = None, center: bool = False):
        self.x = x
        self.y = y
        self.text = text
        self.font = font
        self.color = color or COLOR_TEXT
        self.center = center
        self.visible = True

    def draw(self, screen: pygame.Surface):
        if not self.visible:
            return
        text_surface = self.font.render(self.text, True, self.color)
        if self.center:
            text_rect = text_surface.get_rect(center=(self.x, self.y))
        else:
            text_rect = text_surface.get_rect(topleft=(self.x, self.y))
        screen.blit(text_surface, text_rect)

    def set_text(self, text: str):
        self.text = text


class Panel:
    def __init__(self, x: int, y: int, width: int, height: int,
                 color: Tuple[int, int, int] = None,
                 border_color: Tuple[int, int, int] = None,
                 alpha: int = 200):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color or COLOR_BG
        self.border_color = border_color or COLOR_BORDER
        self.alpha = alpha
        self.visible = True

    def draw(self, screen: pygame.Surface):
        if not self.visible:
            return
        surface = pygame.Surface((self.rect.width, self.rect.height), pygame.SRCALPHA)
        pygame.draw.rect(surface, (*self.color, self.alpha), surface.get_rect(), border_radius=12)
        pygame.draw.rect(surface, self.border_color, surface.get_rect(), 2, border_radius=12)
        screen.blit(surface, self.rect.topleft)
