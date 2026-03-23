import pygame

class Player:
    def __init__(self):
        self.image = pygame.image.load("asset/nave.png").convert_alpha()
        self.image = pygame.transform.scale(self.image,(70,70))

        self.x = 380
        self.y = 500
        self.speed = 6

    def move(self, keys):
        if keys[pygame.K_LEFT]:
            self.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.x += self.speed

    def draw(self, window):
        window.blit(self.image,(self.x,self.y))
        
    def clamp(self):
        self.x = max(0, min(self.x, 600 - 70))