# core/snake.py
import pygame
from collections import deque
from settings import (
    WIDTH, HEIGHT, BLOCK_SIZE,
    BLACK, GREEN
)

class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        self.body = deque()
        self.body.append((WIDTH // 2, HEIGHT // 2))
        self.direction = (0, 0)
        self.grow_pending = 0
        self.speed = 10

    def handle_event(self, event):
        if event.type != pygame.KEYDOWN:
            return

        x, y = self.direction

        if event.key in (pygame.K_LEFT, pygame.K_a) and x != BLOCK_SIZE:
            self.direction = (-BLOCK_SIZE, 0)

        elif event.key in (pygame.K_RIGHT, pygame.K_d) and x != -BLOCK_SIZE:
            self.direction = (BLOCK_SIZE, 0)

        elif event.key in (pygame.K_UP, pygame.K_w) and y != BLOCK_SIZE:
            self.direction = (0, -BLOCK_SIZE)

        elif event.key in (pygame.K_DOWN, pygame.K_s) and y != -BLOCK_SIZE:
            self.direction = (0, BLOCK_SIZE)

    def update(self):
        if self.direction == (0, 0):
            return

        head_x, head_y = self.body[0]
        dx, dy = self.direction

        new_head = (head_x + dx, head_y + dy)
        self.body.appendleft(new_head)

        if self.grow_pending > 0:
            self.grow_pending -= 1
        else:
            self.body.pop()

    def grow(self):
        self.grow_pending += 1

    def collide_wall(self) -> bool:
        x, y = self.body[0]
        return x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT

    def collide_self(self) -> bool:
        return self.body[0] in list(self.body)[1:]

    def collide_food(self, food) -> bool:
        if self.body[0] == food.position:
            self.grow()
            return True
        return False

    def draw(self, screen):
        for segment in self.body:
            pygame.draw.rect(
                screen,
                BLACK,
                (*segment, BLOCK_SIZE, BLOCK_SIZE)
            )
            
            if segment == list(self.body)[0]:
                pygame.draw.rect(
                    screen,
                    GREEN,
                    (*segment, BLOCK_SIZE, BLOCK_SIZE)
                )
