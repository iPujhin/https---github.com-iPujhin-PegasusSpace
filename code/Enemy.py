import pygame
import random

class Enemy:
    def __init__(self):
        self.image = pygame.image.load("asset/npc.png").convert_alpha()
        self.image = pygame.transform.scale(self.image,(50,50))

        self.x = random.randint(0,750)
        self.y = -50
        self.speed = 3

    def move(self):
        self.y += self.speed

    def draw(self, window):
        window.blit(self.image,(self.x,self.y))