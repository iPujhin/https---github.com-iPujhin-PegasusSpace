import pygame
from code.Menu import Menu
from code.Level import Level
from code.Const import MENU_OPTION, WIN_WIDTH, WIN_HEIGHT

class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
        pygame.display.set_caption("Pegasus Space")

    def run(self):
        while True:
            menu = Menu(self.window)
            choice = menu.run()

            if choice == MENU_OPTION[0]:
                level = Level(self.window)
                level.run()

            elif choice == MENU_OPTION[3]:
                pygame.quit()
                quit()