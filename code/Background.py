import pygame

class Background:
    def __init__(self):
        self.image = pygame.image.load("asset/Background.png").convert()

    def draw(self, window):
        window.blit(self.image,(0,0))