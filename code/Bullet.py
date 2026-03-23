import pygame

class Bullet:
    def __init__(self, x, y, image, speed):
        self.x = x
        self.y = y
        self.image = image
        self.speed = speed

    def move(self):
        self.y += self.speed

    def draw(self, window):
        window.blit(self.image,(self.x,self.y))