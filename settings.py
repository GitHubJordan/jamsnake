# settings.py
import pygame

pygame.init()

# Tela
WIDTH, HEIGHT = 800, 600
FPS = 60
BLOCK_SIZE = 20

# Cores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 155, 0)
RED = (255, 0, 0)

# Fontes
FONT_SMALL = pygame.font.SysFont("Arial", 22)
FONT_LARGE = pygame.font.SysFont("Arial", 48, bold=True)
