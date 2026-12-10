import pygame
class Menu:

    def __init__(self, screen):
        self.screen = screen
        self.logo = pygame.transform.scale(pygame.image.load("Aim train logo.png"), (100, 100))
        self.rectForLogo = pygame.Rect(300, 50, 100, 100)   
        self.playLogo = pygame.transform.scale(pygame.image.load("playbutton.png"), (100, 50))
        self.rectForPlayLogo = pygame.Rect(300, 170, 100, 50)
        

    def draw(self):
        self.screen.blit(self.logo, self.rectForLogo)
        self.screen.blit(self.playLogo, self.rectForPlayLogo)

    def isClick():
        pass