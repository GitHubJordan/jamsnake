# ui/menu.py
import pygame
from settings import (
    WIDTH, HEIGHT,
    BLACK, GREEN,
    FONT_LARGE, FONT_SMALL
)
from states import GameState


class Menu:
    def __init__(self, screen):
        self.screen = screen

    def handle_event(self, event, game):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                game.reset()
                game.state = GameState.PLAYING

            elif event.key == pygame.K_ESCAPE:
                game.running = False

    def draw(self):
        title = FONT_LARGE.render("JAM SNAKE", True, GREEN)
        subtitle = FONT_SMALL.render(
            "Pressione ESPAÇO para jogar",
            True,
            BLACK
        )
        controls = FONT_SMALL.render(
            "Setas ou WASD para mover",
            True,
            BLACK
        )
        exit_text = FONT_SMALL.render(
            "ESC para sair",
            True,
            BLACK
        )

        self.screen.blit(
            title,
            (WIDTH // 2 - title.get_width() // 2, HEIGHT // 3)
        )
        self.screen.blit(
            subtitle,
            (WIDTH // 2 - subtitle.get_width() // 2, HEIGHT // 2)
        )
        self.screen.blit(
            controls,
            (WIDTH // 2 - controls.get_width() // 2, HEIGHT // 2 + 40)
        )
        self.screen.blit(
            exit_text,
            (WIDTH // 2 - exit_text.get_width() // 2, HEIGHT // 2 + 80)
        )
