# core/food.py
import random
import pygame
from settings import (
    WIDTH, HEIGHT, BLOCK_SIZE,
    RED
)

class Food:
    def __init__(self, snake):
        self.position = (0, 0)
        self.respawn(snake)

    def respawn(self, snake):
        while True:
            x = random.randrange(0, WIDTH, BLOCK_SIZE)
            y = random.randrange(0, HEIGHT, BLOCK_SIZE)

            if (x, y) not in snake.body:
                self.position = (x, y)
                break

    def draw(self, screen):
        pygame.draw.rect(
            screen,
            RED,
            (*self.position, BLOCK_SIZE, BLOCK_SIZE)
        )
