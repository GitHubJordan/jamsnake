# ui/hud.py
import pygame
from settings import (
    WIDTH,
    GREEN,
    BLACK,
    FONT_SMALL
)

class HUD:
    def __init__(self, score):
        self.score = score

    def draw(self, screen):
        text = FONT_SMALL.render(
            f"Pontos: {self.score.score}  |  Recorde: {self.score.highscore}",
            True,
            GREEN
        )
        screen.blit(text, (20, 10))

        # Linha separadora
        pygame.draw.line(
            screen,
            BLACK,
            (0, 40),
            (WIDTH, 40),
            2
        )

    def draw_pause(self, screen):
        pause_text = FONT_SMALL.render(
            "PAUSADO - Pressione P para continuar",
            True,
            BLACK
        )
        screen.blit(
            pause_text,
            (
                WIDTH // 2 - pause_text.get_width() // 2,
                60
            )
        )
