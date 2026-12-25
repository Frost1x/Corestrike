import pygame 

class Stats:
    def __init__(self, screen, highestHits, highestAccuracy):
        self.screen = screen 
        self.hits = highestHits 
        self.accuracy = highestAccuracy
        self.hitSurfaceFont = pygame.font.SysFont("Arial", 36)
        self.hitTextSurface = self.hitSurfaceFont.render("Highest Hits: " + str(self.hits), True, (255, 0, 0))
        self.hitRect = self.hitTextSurface.get_rect()
        self.hitRect.center = (370, 220)
        self.accuracySurfaceFont = pygame.font.SysFont("Arial", 36)
        self.accuracyTextSurface = self.accuracySurfaceFont.render("Highest Accuracy: " + str(self.accuracy) + "% ", True, (255, 0, 0))
        self.accuracyRect = self.accuracyTextSurface.get_rect()
        self.accuracyRect.center = (370, 260)


    def drawStats(self):
        self.screen.blit(self.hitTextSurface, self.hitRect)
        self.screen.blit(self.accuracyTextSurface, self.accuracyRect)

    def checkReturnHome(self):
        self.screen.fill((0, 0, 0))
