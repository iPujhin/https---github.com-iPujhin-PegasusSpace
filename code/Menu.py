import pygame.image

from pygame import Surface, Rect
from pygame.font import Font
from code.Const import MENU_OPTION, COLOR_WHITE, COLOR_YELLOW


class Menu:

    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load('./asset/menuimg.png')
        self.rect = self.surf.get_rect(left= 0, top = 0)

    
    def run(self, ):
        menu_option = 0
        pygame.mixer_music.load('./asset/menuSound.wav')
        pygame.mixer_music.play(-1)
        while True:
            #draw the background
            self.window.blit(source=self.surf, dest=self.rect)

            #draw the text menu 
            for i in range(len(MENU_OPTION)):
                if i == menu_option:
                    self.menu_text(20,MENU_OPTION[i], COLOR_YELLOW,(50,20+i*40))
                else:
                    self.menu_text(20,MENU_OPTION[i], COLOR_WHITE,(50,20+i*40))
            pygame.display.flip()

            # check for all events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit() # close window
                    quit() #end pygame
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN: #down key
                        if menu_option < len(MENU_OPTION) - 1:
                            menu_option += 1 
                        else:
                            menu_option = 0
                    if event.key == pygame.K_UP: #up KEY
                        if menu_option > 0:
                            menu_option -= 1 
                        else:
                            menu_option = len(MENU_OPTION) -1
                    if event.key == pygame.K_RETURN: #enter 
                        return MENU_OPTION[menu_option]
                

            #update screen (ALWAYS LAST)
            

    def menu_text(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple):
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Typewriter", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(source=text_surf, dest=text_rect)

        def menu_text(self, text, color, pos):
            text_surf = self.font.render(text, True, color)
            text_rect = text_surf.get_rect(center=pos)
            self.window.blit(text_surf, text_rect)
                #update screen (ALWAYS LAST)