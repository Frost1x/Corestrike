import pygame

class gameover:
    def __init__(self, screen):
        self.screen = screen
        self.playAgain = pygame.transform.scale(pygame.image.load("play again.png"), (100, 50))
        self.home = pygame.transform.scale(pygame.image.load("homebutton.png"), (100, 50))
        self.rectPlayAgain = pygame.Rect(320, 270, 100, 50)
        self.rectHome = pygame.Rect(320, 330, 100, 50)
        self.myMouseX = pygame.mouse.get_pos()[0]
        self.myMouseY = pygame.mouse.get_pos()[1]
        
    def drawGameOver(self):
        self.screen.blit(self.playAgain, self.rectPlayAgain)
        self.screen.blit(self.home, self.rectHome)

    def checkReturnHomeOrPlayAgain(self):
        self.screen.fill((0, 0, 0))
        if pygame.mouse.get_pressed()[0]:
            triggerButton = pygame.draw.rect(self.screen, (0,0,0), (self.myMouseX, self.myMouseY, 1, 1))
            if triggerButton.colliderect(self.rectPlayAgain):
                return True 
            if triggerButton.colliderect(self.rectHome):
                return False 

    


