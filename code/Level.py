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

        self.score = 0
        self.player.life = 100

        self.last_enemy_shot = 0
        self.pause = False

        self.font = pygame.font.SysFont(None,30)

        #Player laser 
        self.laser = pygame.image.load("asset/laser2.png").convert_alpha()
        self.laser = pygame.transform.scale(self.laser,(10,30))

        #Enemy laser 
        self.enemy_laser = pygame.image.load("asset/laser1.png").convert_alpha()
        self.enemy_laser = pygame.transform.scale(self.enemy_laser,(10,30))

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

            #Event
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

                if event.type == pygame.KEYDOWN:

                    #Player shoot
                    if event.key == pygame.K_SPACE and not self.pause:
                        if len(self.bullets) < 5:
                            self.bullets.append(
                                Bullet(self.player.x+30, self.player.y, self.laser, -10)
                            )
                            self.shoot_sound.play()

                    #Pause
                    if event.key == pygame.K_p:
                        self.pause = not self.pause

                    #Reload
                    if self.pause and event.key == pygame.K_r:
                        self.__init__(self.window)

                    #Menu
                    if self.pause and event.key == pygame.K_m:
                        return

            keys = pygame.key.get_pressed()

            if not self.pause:
                self.player.move(keys)
                self.player.clamp()

            tempo = pygame.time.get_ticks()

            #Enemy shoot
            if not self.pause and tempo - self.last_enemy_shot > 2000 and self.enemies:
                enemy = random.choice(self.enemies)

                self.enemy_bullets.append(
                    Bullet(enemy.x+20, enemy.y, self.enemy_laser, 7)
                )

                self.enemy_shoot_sound.play()
                self.last_enemy_shot = tempo

            #SPAWN
            if not self.pause and len(self.enemies) < 10 and random.randint(1,70) == 1:
                self.enemies.append(Enemy())

            #Moviment
            if not self.pause:
                for enemy in self.enemies:
                    enemy.move()

                for bullet in self.bullets:
                    bullet.move()

                for bullet in self.enemy_bullets:
                    bullet.move()

            #remove border 
            for bullet in self.bullets[:]:
                if bullet.y < 0:
                    self.bullets.remove(bullet)

            for bullet in self.enemy_bullets[:]:
                if bullet.y > 600:
                    self.enemy_bullets.remove(bullet)

            #Impact player 
            if not self.pause:
                for bullet in self.bullets[:]:
                    for enemy in self.enemies[:]:
                        if abs(bullet.x - enemy.x) < 40 and abs(bullet.y - enemy.y) < 40:
                            self.bullets.remove(bullet)
                            self.enemies.remove(enemy)

                            self.score += 1
                            self.explosions.append([enemy.x, enemy.y, 10])
                            self.explosion_sound.play()
                            break

            #Enemy shoot target player 
            for bullet in self.enemy_bullets[:]:
                if abs(bullet.x - self.player.x) < 40 and abs(bullet.y - self.player.y) < 40:
                    self.enemy_bullets.remove(bullet)
                    self.player.life -= 10

            #Impact rigth
            for enemy in self.enemies[:]:
                if abs(enemy.x - self.player.x) < 40 and abs(enemy.y - self.player.y) < 40:
                    self.enemies.remove(enemy)
                    self.player.life -= 20

            #Game over
            if self.player.life <= 0:
                font = pygame.font.SysFont(None,60)
                txt = font.render("GAME OVER", True, (255,0,0))
                self.window.blit(txt,(150,250))

                pygame.display.flip()
                pygame.time.delay(3000)
                return

            #Draw
            self.draw()

            #Explosion
            for exp in self.explosions[:]:
                self.window.blit(self.explosion_img, (exp[0], exp[1]))
                exp[2] -= 1

                if exp[2] <= 0:
                    self.explosions.remove(exp)

            #Pause
            if self.pause:
                overlay = pygame.Surface((600,570))
                overlay.set_alpha(150)
                overlay.fill((0,0,0))
                self.window.blit(overlay,(0,0))

                font = pygame.font.SysFont(None,50)

                self.window.blit(font.render("PAUSE", True, (255,255,255)), (230,200))
                self.window.blit(font.render("R - Reiniciar", True, (255,255,255)), (200,260))
                self.window.blit(font.render("M - Menu", True, (255,255,255)), (220,320))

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

        #HUD
        life_txt = self.font.render(f"LIFE: {self.player.life}", True, (255,255,255))
        score_txt = self.font.render(f"SCORE: {self.score}", True, (255,255,0))

        self.window.blit(life_txt,(10,10))
        self.window.blit(score_txt,(10,40))