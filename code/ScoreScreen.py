import pygame
import json

class ScoreScreen:
    def __init__(self, window):
        self.window = window
        self.font = pygame.font.SysFont(None,30)

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return

            self.window.fill((0,0,0))

            try:
                with open("score.json","r") as f:
                    scores = json.load(f)
            except:
                scores = []

            y = 50
            for s in scores[::-1]:
                txt = self.font.render(f"{s['data']} - {s['score']}", True, (255,255,255))
                self.window.blit(txt,(50,y))
                y += 30

            pygame.display.flip()