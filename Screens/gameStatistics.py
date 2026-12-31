import pygame 

class Stats:
    def __init__(self, screen, highestHits, highestAccuracy, highestReactionTime):
        self.screen = screen 
        self.hits = highestHits 
        self.accuracy = highestAccuracy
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
        #implement back button on the top left

    def drawStats(self):
        self.screen.blit(self.hitTextSurface, self.hitRect)
        self.screen.blit(self.accuracyTextSurface, self.accuracyRect)
        self.screen.blit(self.reactionTimeTextSurface, self.reactionTimeRect)

    def checkReturnHome(self):
        self.screen.fill((0, 0, 0))
