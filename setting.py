import pygame 


class Settings:
    def __init__(self, screen):
        self.screen = screen
        self.graphicsQualityFont = pygame.font.SysFont("Arial", 36)
        self.graphicsTextSurface = self.graphicsQualityFont.render("Display Settings", True,(255, 255, 255))
        self.graphicsRect = self.graphicsTextSurface.get_rect()
        self.graphicsRect.center = (120, 50)


    def drawSettings(self):
        self.screen.blit(self.graphicsTextSurface, self.graphicsRect)
    
    def displaySettings(self):
        self.screen.fill((17, 24, 39))
        

        


