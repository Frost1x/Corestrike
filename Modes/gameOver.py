import pygame

class gameover:
    def __init__(self, screen, currentShots, currentHits, currentMiss, currentReactionTime):
        self.screen = screen
        self.playAgain = pygame.transform.scale(pygame.image.load("Assets/play again.png"), (100, 50))
        self.home = pygame.transform.scale(pygame.image.load("Assets/homebutton.png"), (100, 50))
        self.rectPlayAgain = pygame.Rect(320, 370, 100, 50)
        self.rectHome = pygame.Rect(320, 430, 100, 50)
        self.myMouseX = pygame.mouse.get_pos()[0]
        self.myMouseY = pygame.mouse.get_pos()[1]
        self.shots = currentShots
        self.hits = currentHits
        self.miss = currentMiss
        self.reactionTime = currentReactionTime
        self.accuracySurfaceFont = pygame.font.SysFont("Arial", 36)
        self.accuracyTextSurface = self.accuracySurfaceFont.render("Accuracy: " + str(int(float((self.hits / self.shots) * 100))) + "%", True, (255, 0, 0))
        self.accuracyRect = self.accuracyTextSurface.get_rect()
        self.accuracyRect.center = (370, 220)
        self.hitSurfaceFont = pygame.font.SysFont("Arial", 36)
        self.hitTextSurface = self.hitSurfaceFont.render("Hit: " + str(int(self.hits)), True, (255, 0, 0))
        self.hitRect = self.hitTextSurface.get_rect()
        self.hitRect.center = (370, 180)
        self.missSurfaceFont = pygame.font.SysFont("Arial", 36)
        self.missTextSurface = self.missSurfaceFont.render("Miss: " + str(int(self.miss - 1)), True, (255, 0, 0))
        self.missRect = self.missTextSurface.get_rect()
        self.missRect.center = (370, 255)
        self.reactionTimeSurfaceFont = pygame.font.SysFont("Arial", 36)
        self.reactionTimeSurface = self.reactionTimeSurfaceFont.render("Reaction time: " + str(int(self.reactionTime)) + "ms", True, (255, 0, 0))
        self.reactionTimeRect = self.reactionTimeSurface.get_rect()
        self.reactionTimeRect.center = (370, 290)

    def drawGameOver(self):
        self.screen.blit(self.playAgain, self.rectPlayAgain)
        self.screen.blit(self.home, self.rectHome)
        self.screen.blit(self.accuracyTextSurface, self.accuracyRect)
        self.screen.blit(self.hitTextSurface, self.hitRect)
        self.screen.blit(self.missTextSurface, self.missRect)
        self.screen.blit(self.reactionTimeSurface, self.reactionTimeRect)

    def checkReturnHomeOrPlayAgain(self):
        self.screen.fill((0, 0, 0))
        if pygame.mouse.get_pressed()[0]:
            triggerButton = pygame.draw.rect(self.screen, (0,0,0), (self.myMouseX, self.myMouseY, 1, 1))
            if triggerButton.colliderect(self.rectPlayAgain):
                return True 
            if triggerButton.colliderect(self.rectHome):
                return False 

    


