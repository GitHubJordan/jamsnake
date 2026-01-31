# core/score.py
import pygame
import os
from settings import (
    WIDTH, HEIGHT,
    GREEN, RED, BLACK,
    FONT_SMALL, FONT_LARGE
)

HIGHSCORE_FILE = "highscore.txt"


class Score:
    def __init__(self):
        self.score = 0
        self.highscore = self.load_highscore()

    def add(self, value=1):
        self.score += value
        if self.score > self.highscore:
            self.highscore = self.score
            self.save_highscore()

    def reset(self):
        self.score = 0

    def load_highscore(self) -> int:
        if not os.path.exists(HIGHSCORE_FILE):
            return 0
        try:
            with open(HIGHSCORE_FILE, "r") as f:
                return int(f.read())
        except:
            return 0

    def save_highscore(self):
        with open(HIGHSCORE_FILE, "w") as f:
            f.write(str(self.highscore))

    # ---------------- UI ---------------- #

    def draw(self, screen):
        text = FONT_SMALL.render(
            f"Pontos: {self.score} | Recorde: {self.highscore}",
            True,
            GREEN
        )
        screen.blit(text, (20, 20))

    def draw_game_over(self, screen):
        title = FONT_LARGE.render("GAME OVER", True, RED)
        score_text = FONT_SMALL.render(
            f"Sua pontuação: {self.score}",
            True,
            BLACK
        )
        high_text = FONT_SMALL.render(
            f"Recorde: {self.highscore}",
            True,
            BLACK
        )
        hint = FONT_SMALL.render(
            "Pressione ESPAÇO para jogar novamente",
            True,
            BLACK
        )

        screen.blit(
            title,
            (WIDTH // 2 - title.get_width() // 2, HEIGHT // 3)
        )
        screen.blit(
            score_text,
            (WIDTH // 2 - score_text.get_width() // 2, HEIGHT // 2)
        )
        screen.blit(
            high_text,
            (WIDTH // 2 - high_text.get_width() // 2, HEIGHT // 2 + 40)
        )
        screen.blit(
            hint,
            (WIDTH // 2 - hint.get_width() // 2, HEIGHT // 2 + 100)
        )
