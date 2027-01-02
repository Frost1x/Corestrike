import pygame 

class Stats:
    def __init__(self, screen, highestHits, lowestMiss ,highestAccuracy, highestReactionTime):
        self.screen = screen 
        self.hits = highestHits 
        self.accuracy = highestAccuracy
        self.miss = lowestMiss
        self.highestReactionTime = highestReactionTime
        self.hitSurfaceFont = pygame.font.SysFont("Arial", 36)
        self.hitTextSurface = self.hitSurfaceFont.render("Highest Hits: " + str(self.hits), True, (255, 0, 0))
        self.hitRect = self.hitTextSurface.get_rect()
        self.hitRect.center = (370, 220)
        self.accuracySurfaceFont = pygame.font.SysFont("Arial", 36)
        self.accuracyTextSurface = self.accuracySurfaceFont.render("Highest Accuracy: " + str(self.accuracy) + "% ", True, (255, 0, 0))
        self.accuracyRect = self.accuracyTextSurface.get_rect()
        self.accuracyRect.center = (370, 260)
        self.reactionTimeSurfaceFont = pygame.font.SysFont("Arial", 36)
        self.reactionTimeTextSurface = self.reactionTimeSurfaceFont.render("Highest Reaction Time: " + str(self.highestReactionTime) + " ms", True, (255, 0, 0))
        self.reactionTimeRect = self.reactionTimeTextSurface.get_rect()
        self.reactionTimeRect.center = (400, 310)
        self.missSurfaceFont = pygame.font.SysFont("Arial", 36)
        self.missTextSurface = self.missSurfaceFont.render("Lowest Miss: " + str(int(self.miss) - 1), True, (255, 0, 0))
        self.missRect = self.missTextSurface.get_rect()
        self.missRect.center = (310, 350)
        self.backButton = pygame.transform.scale(pygame.image.load("Assets/backbutton.png"), (100, 50))
        self.rectForBack = pygame.Rect(10, 540, 100, 100)
        

    def drawStats(self):
        self.screen.blit(self.hitTextSurface, self.hitRect)
        self.screen.blit(self.accuracyTextSurface, self.accuracyRect)
        self.screen.blit(self.reactionTimeTextSurface, self.reactionTimeRect)
        self.screen.blit(self.missTextSurface, self.missRect)
        self.screen.blit(self.backButton, self.rectForBack)

    def checkReturnHome(self):
        self.screen.fill((0, 0, 0))
        myMouseX = pygame.mouse.get_pos()[0]
        myMouseY = pygame.mouse.get_pos()[1]
        if pygame.mouse.get_pressed()[0]:
            triggerButton1 = pygame.draw.rect(self.screen, (0,0,0), (myMouseX, myMouseY, 1,1))
            if triggerButton1.colliderect(self.rectForBack):
                return True

    #Implement historical performance trends, MATPLOTLIB