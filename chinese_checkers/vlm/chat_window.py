import pygame
from config import *


class ChatWindow:
    def __init__(self, rect):
        self.rect = pygame.Rect(rect)
        self.messages = []
        self.font = None
        self.input_text = ""
        self.active = False

    def add_message(self, sender, text):
        self.messages.append({"sender": sender, "text": text})
        if len(self.messages) > 50:
            self.messages.pop(0)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.active = self.rect.collidepoint(event.pos)

    def draw(self, screen):
        pygame.draw.rect(screen, COLOR_PANEL, self.rect, border_radius=8)
        pygame.draw.rect(screen, COLOR_BORDER, self.rect, 2, border_radius=8)

        y = self.rect.top + 10
        for msg in self.messages[-10:]:
            text = f"{msg['sender']}: {msg['text']}"
            if self.font:
                surf = self.font.render(text, True, COLOR_TEXT)
                screen.blit(surf, (self.rect.left + 10, y))
            y += 20
