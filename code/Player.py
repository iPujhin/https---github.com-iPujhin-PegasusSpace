import pygame

class Player:
    def __init__(self):
        self.x = 250
        self.y = 450
        self.speed = 5
        self.life = 100

        self.image = pygame.image.load("asset/nave.png").convert_alpha()
        self.image = pygame.transform.scale(self.image,(60,60))

    def move(self, keys):
        if keys[pygame.K_a]:
            self.x -= self.speed
        if keys[pygame.K_d]:
            self.x += self.speed

    def clamp(self):
        if self.x < 0:
            self.x = 0
        if self.x > 540:
            self.x = 540

    def draw(self, window):
        window.blit(self.image,(self.x,self.y))