import pygame

class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.logo = pygame.transform.scale(pygame.image.load("Aim train logo.png"), (100, 100))
        self.rectForLogo = pygame.Rect(300, 50, 100, 100)   
        self.playLogo = pygame.transform.scale(pygame.image.load("playbutton.png"), (100, 50))
        self.rectForPlayLogo = pygame.Rect(300, 170, 100, 50)
        self.settingsLogo = pygame.transform.scale(pygame.image.load("settingsbutton.png"), (100, 50))
        self.rectForSettingsLogo = pygame.Rect(300, 230, 100, 50)

    def draw(self):
        self.screen.blit(self.logo, self.rectForLogo)
        self.screen.blit(self.playLogo, self.rectForPlayLogo)
        self.screen.blit(self.settingsLogo, self.rectForSettingsLogo)

    def isClick(self):
        myMouseX = pygame.mouse.get_pos()[0]
        myMouseY = pygame.mouse.get_pos()[1]
        if pygame.mouse.get_pressed()[0]:
            triggerButton = pygame.draw.rect(self.screen, (0,0,0), (myMouseX, myMouseY, 1,1))
            if triggerButton.colliderect(self.rectForPlayLogo):
                return True

    def isSettingsClick(self):
        myMouseX = pygame.mouse.get_pos()[0]
        myMouseY = pygame.mouse.get_pos()[1]
        if pygame.mouse.get_pressed()[0]:
            triggerButton = pygame.draw.rect(self.screen, (0,0,0), (myMouseX, myMouseY, 1,1))
            if triggerButton.colliderect(self.rectForSettingsLogo):
                return True 

    def isStatsClick(self):
        myMouseX = pygame.mouse.get_pos()[0]
        myMouseY = pygame.mouse.get_pos()[1]
        if pygame.mouse.get_pressed()[0]:
            pass 