import pygame
from entities.player import Player

class Map1:
    def __init__(self):
        self.player = Player(945, 525)

    def handle_event(self, event):
        pass

    def update(self):
        self.player.update()

    def draw(self, screen):
        screen.fill((40, 45, 50))
        self.player.draw(screen)
