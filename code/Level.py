import pygame
import random
from code.Player import Player
from code.Enemy import Enemy
from code.Bullet import Bullet
from code.Background import Background

class Level:
    def __init__(self, window):
        self.window = window
        self.player = Player()
        self.background = Background()

        self.enemies = []
        self.bullets = []
        self.enemy_bullets = []
        self.explosions = []

        self.last_enemy_shot = 0
        self.pause = False

        self.laser = pygame.image.load("asset/laser2.png").convert_alpha()
        self.laser = pygame.transform.scale(self.laser,(10,30))

        self.clock = pygame.time.Clock()
        pygame.mixer.init()

        self.shoot_sound = pygame.mixer.Sound("asset/playerShot.wav")
        self.enemy_shoot_sound = pygame.mixer.Sound("asset/enemyShot.wav")
        self.explosion_sound = pygame.mixer.Sound("asset/explosion.wav")

        pygame.mixer.music.load("asset/battleSound.wav")
        pygame.mixer.music.play(-1)

        self.explosion_img = pygame.image.load("asset/explosao.png").convert_alpha()
        self.explosion_img = pygame.transform.scale(self.explosion_img,(50,50))

    def run(self):
        while True:

            # EVENTOS
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_SPACE and not self.pause:
                        if len(self.bullets) < 5:
                            self.bullets.append(
                                Bullet(self.player.x+30, self.player.y, self.laser, -10)
                            )
                            self.shoot_sound.play()

                    if event.key == pygame.K_p:
                        self.pause = not self.pause

                    if self.pause and event.key == pygame.K_r:
                        self.__init__(self.window)

                    if self.pause and event.key == pygame.K_m:
                        return

            keys = pygame.key.get_pressed()

            if not self.pause:
                self.player.move(keys)
                self.player.clamp()

            tempo = pygame.time.get_ticks()

            # TIRO INIMIGO
            if not self.pause and tempo - self.last_enemy_shot > 2000 and self.enemies:
                enemy = random.choice(self.enemies)

                self.enemy_bullets.append(
                    Bullet(enemy.x+20, enemy.y, self.laser, 7)
                )

                self.enemy_shoot_sound.play()
                self.last_enemy_shot = tempo

            # SPAWN INIMIGO (limitado)
            if not self.pause and len(self.enemies) < 10 and random.randint(1,70) == 1:
                self.enemies.append(Enemy())

            # MOVER INIMIGOS
            if not self.pause:
                for enemy in self.enemies:
                    enemy.move()

            # MOVER TIROS
            if not self.pause:
                for bullet in self.bullets:
                    bullet.move()

                for bullet in self.enemy_bullets:
                    bullet.move()

            # REMOVER FORA DA TELA
            for bullet in self.bullets[:]:
                if bullet.y < 0:
                    self.bullets.remove(bullet)

            for bullet in self.enemy_bullets[:]:
                if bullet.y > 600:
                    self.enemy_bullets.remove(bullet)

            # COLISÃO OTIMIZADA
            if not self.pause:
                for bullet in self.bullets[:]:
                    hit = None

                    for enemy in self.enemies:
                        if abs(bullet.x - enemy.x) < 40 and abs(bullet.y - enemy.y) < 40:
                            hit = enemy
                            break

                    if hit:
                        self.bullets.remove(bullet)
                        self.enemies.remove(hit)
                        self.explosions.append([hit.x, hit.y, 10])
                        self.explosion_sound.play()

            # DESENHAR
            self.draw()

            # EXPLOSÕES
            for exp in self.explosions[:]:
                self.window.blit(self.explosion_img, (exp[0], exp[1]))
                exp[2] -= 1

                if exp[2] <= 0:
                    self.explosions.remove(exp)

            # PAUSE OVERLAY
            if self.pause:
                overlay = pygame.Surface((600,570))
                overlay.set_alpha(150)
                overlay.fill((0,0,0))
                self.window.blit(overlay,(0,0))

                font = pygame.font.SysFont(None,50)

                txt = font.render("PAUSE", True, (255,255,255))
                self.window.blit(txt,(230,200))

                r_txt = font.render("R - Reiniciar", True, (255,255,255))
                self.window.blit(r_txt,(200,260))

                m_txt = font.render("M - Menu", True, (255,255,255))
                self.window.blit(m_txt,(220,320))

            pygame.display.flip()
            self.clock.tick(60)

    def draw(self):
        self.background.draw(self.window)
        self.player.draw(self.window)

        for enemy in self.enemies:
            enemy.draw(self.window)

        for bullet in self.enemy_bullets:
            bullet.draw(self.window)

        for bullet in self.bullets:
            bullet.draw(self.window)