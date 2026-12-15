import pygame 

class Settings:
    def __init__(self, screen):
        self.screen = screen
        self.displayFont = pygame.font.SysFont("Arial", 36)
        self.displayTextSurface = self.displayFont.render("Display", True,(255, 255, 255))
        self.displayRect = self.displayTextSurface.get_rect()
        self.displayRect.center = (70, 50)

        self.fpsFont = pygame.font.SysFont("Arial", 20)
        self.fpsTextSurface = self.fpsFont.render("FPS Limit", True, (255, 255, 255))
        self.fpsRect = self.fpsTextSurface.get_rect()
        self.fpsRect.center = (70, 90)

        self.myMouseX = pygame.mouse.get_pos()[0]
        self.myMouseY = pygame.mouse.get_pos()[1]
       
    
    def drawSettings(self):
        self.screen.blit(self.displayTextSurface, self.displayRect)
        self.screen.blit(self.fpsTextSurface, self.fpsRect)

    def displaySettings(self):
        self.screen.fill((17, 24, 39))
        self.myMouseX = pygame.mouse.get_pos()[0]
        self.myMouseY = pygame.mouse.get_pos()[1]
        demoRect = pygame.draw.rect(self.screen,(0, 0, 255), (self.myMouseX, self.myMouseY, 1, 1))
        targetRect = pygame.draw.rect(self.screen,(255, 0, 0), (40, 50, 50, 50))
        if demoRect.colliderect(targetRect):
            print("true")

        


