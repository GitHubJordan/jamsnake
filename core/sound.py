# core/sound.py
import pygame
import os

class SoundManager:
    def __init__(self):
        pygame.mixer.init()

        self.music_volume = 0.4
        self.effect_volume = 0.6

        self.sounds = {
            "eat": pygame.mixer.Sound("assets/sounds/eat.wav"),
            "game_over": pygame.mixer.Sound("assets/sounds/game_over.wav"),
        }

        for sound in self.sounds.values():
            sound.set_volume(self.effect_volume)

    def play_music(self, path, loop=True):
        pygame.mixer.music.load(path)
        pygame.mixer.music.set_volume(self.music_volume)
        pygame.mixer.music.play(-1 if loop else 0)

    def stop_music(self):
        pygame.mixer.music.stop()

    def play_effect(self, name):
        if name in self.sounds:
            self.sounds[name].play()

    def stop_effect(self, name):
        if name in self.sounds:
            self.sounds[name].stop()
