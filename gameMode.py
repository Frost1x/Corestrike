import pygame
#from flickMode import flick
class GameMode:
    def __init__(self, screen):
        self.screen = screen
        self.logo = pygame.transform.scale(pygame.image.load("Aim train logo.png"), (100, 100))
        self.rectForLogo = pygame.Rect(300, 50, 100, 100) 
        self.flickLogo = pygame.transform.scale(pygame.image.load("flickbutton.png"), (100, 50))
        self.rectForFlickLogo = pygame.Rect(100, 170, 100, 50)

    def drawGameMode(self):
        self.screen.blit(self.logo, self.rectForLogo)
        #self.screen.blit(self.flickLogo, self.rectForFlickLogo)

    def drawFlickMode(self):
        # self.screen.fill((0,0, 0))
        self.screen.blit(self.logo, self.rectForLogo)
        self.screen.blit(self.flickLogo, self.rectForFlickLogo)

    def isFlickModeClick(self):
        self.screen.fill((0,0, 0))
        myMouseX = pygame.mouse.get_pos()[0]
        myMouseY = pygame.mouse.get_pos()[1]
        if pygame.mouse.get_pressed()[0]:
            triggerButton1 = pygame.draw.rect(self.screen, (0,0,0), (myMouseX, myMouseY, 1,1))
            if triggerButton1.colliderect(self.rectForFlickLogo):
                return True
