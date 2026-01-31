# game.py
import pygame
from settings import WIDTH, HEIGHT, FPS, WHITE
from states import GameState
from ui.menu import Menu
from ui.hud import HUD
from core.snake import Snake
from core.food import Food
from core.score import Score
from core.sound import SoundManager

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("JAM SNAKE")
        self.clock = pygame.time.Clock()
        self.running = True

        self.sound = SoundManager()
        self.sound.play_music("assets/music/background.mp3")

        self.state = GameState.MENU
        self.menu = Menu(self.screen)

        self.reset()

    def reset(self):
        self.snake = Snake()
        self.food = Food(self.snake)
        self.score = Score()
        self.hud = HUD(self.score)

    def run(self):
        while self.running:
            self.clock.tick(FPS)
            self.handle_events()
            self.update()
            self.draw()

        pygame.quit()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if self.state == GameState.MENU:
                self.menu.handle_event(event, self)

            elif self.state == GameState.PLAYING:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_p:
                    self.state = GameState.PAUSED
                else:
                    self.snake.handle_event(event)

            elif self.state == GameState.PAUSED:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_p:
                    self.state = GameState.PLAYING

            elif self.state == GameState.GAME_OVER:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    self.reset()
                    self.sound.stop_effect("game_over")
                    self.state = GameState.PLAYING
                    self.sound.play_music("assets/music/background.mp3")
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    self.running = False

    def update(self):
        if self.state == GameState.PLAYING:
            self.snake.update()
            if self.snake.collide_wall() or self.snake.collide_self():
                self.sound.stop_music()
                self.sound.play_effect("game_over")
                self.state = GameState.GAME_OVER

            if self.snake.collide_food(self.food):
                self.score.add()
                self.sound.play_effect("eat")
                self.food.respawn(self.snake)
            
            self.snake.speed = min(10 + self.score.score * 0.2, 25)
            self.clock.tick(self.snake.speed)

    def draw(self):
        self.screen.fill(WHITE)

        if self.state == GameState.MENU:
            self.menu.draw()

        elif self.state == GameState.PLAYING:
            self.food.draw(self.screen)
            self.snake.draw(self.screen)
            self.score.draw(self.screen)

        elif self.state == GameState.PAUSED:
            self.food.draw(self.screen)
            self.snake.draw(self.screen)
            self.hud.draw(self.screen)
            self.hud.draw_pause(self.screen)

        elif self.state == GameState.GAME_OVER:
            self.score.draw_game_over(self.screen)

        pygame.display.flip()
