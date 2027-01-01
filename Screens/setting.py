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
        self.fps30Logo = pygame.transform.scale(pygame.image.load("Assets/30fpsbutton.png"), (100, 50))
        self.rectForfps30Logo = pygame.Rect(120, 80, 100, 50)
        self.fps60Logo = pygame.transform.scale(pygame.image.load("Assets/60fpsbutton.png"), (100, 50))
        self.rectForfps60Logo = pygame.Rect(250, 80, 100, 50)
        self.fps120Logo = pygame.transform.scale(pygame.image.load("Assets/120fpsbutton.png"), (100, 50))
        self.rectForfps120Logo = pygame.Rect(380, 80, 100, 50)
        self.fps144Logo = pygame.transform.scale(pygame.image.load("Assets/144fpsbutton.png"), (100, 50))
        self.rectForfps144Logo = pygame.Rect(510, 80, 100, 50)
        self.fps165Logo = pygame.transform.scale(pygame.image.load("Assets/165fpsbutton.png"), (100, 50))
        self.rectForfps165Logo = pygame.Rect(640, 80, 100, 50)
        self.fps240Logo = pygame.transform.scale(pygame.image.load("Assets/240fpsbutton.png"), (100, 50))
        self.rectForfps240Logo = (120, 150, 100, 50)
        self.fpsUnlimitedLogo = pygame.transform.scale(pygame.image.load("Assets/unlimitedfpsbutton.png"), (100, 50))
        self.rectForUnlimitedLogo = pygame.Rect(251, 150, 100, 50)
        self.fpsOnFont = pygame.font.SysFont("Arial", 20)
        self.fpsOnFontTextSurface = self.fpsFont.render("FPS", True, (255, 255, 255))
        self.fpsOnRect = self.fpsOnFontTextSurface.get_rect()
        self.fpsOnRect = (35, 220)
        self.onLogo = pygame.transform.scale(pygame.image.load("Assets/on.png"), (100, 50))
        self.rectForOnLogo = pygame.Rect(100, 220, 100, 50)
        self.offLogo = pygame.transform.scale(pygame.image.load("Assets/off.png"), (100, 50))
        self.rectForOffLogo = pygame.Rect(230, 220, 100, 50)
        self.backButton = pygame.transform.scale(pygame.image.load("Assets/backbutton.png"), (100, 50))
        self.rectBackButton = pygame.Rect(10, 540, 100, 50)
        self.myMouseX = pygame.mouse.get_pos()[0]
        self.myMouseY = pygame.mouse.get_pos()[1]

    def drawSettings(self):
        self.screen.fill((17, 24, 39))
        self.screen.blit(self.displayTextSurface, self.displayRect)
        self.screen.blit(self.fpsTextSurface, self.fpsRect)
        self.screen.blit(self.fps30Logo, self.rectForfps30Logo)
        self.screen.blit(self.fps60Logo, self.rectForfps60Logo)
        self.screen.blit(self.fps120Logo, self.rectForfps120Logo)
        self.screen.blit(self.fps144Logo, self.rectForfps144Logo)
        self.screen.blit(self.fps165Logo, self.rectForfps165Logo)
        self.screen.blit(self.fps240Logo, self.rectForfps240Logo)
        self.screen.blit(self.fpsUnlimitedLogo, self.rectForUnlimitedLogo)
        self.screen.blit(self.fpsOnFontTextSurface, self.fpsOnRect)
        self.screen.blit(self.onLogo, self.rectForOnLogo)
        self.screen.blit(self.offLogo, self.rectForOffLogo)
        self.screen.blit(self.backButton, self.rectBackButton)


    def get30Fps(self):
        self.myMouseX = pygame.mouse.get_pos()[0]
        self.myMouseY = pygame.mouse.get_pos()[1]
        if pygame.mouse.get_pressed()[0]:
            triggerButton = pygame.draw.rect(self.screen, (0, 0, 255), (self.myMouseX, self.myMouseY, 1, 1))
            if triggerButton.colliderect(self.rectForfps30Logo):
                return True 
        
    def get60Fps(self):
        self.myMouseX = pygame.mouse.get_pos()[0]
        self.myMouseY = pygame.mouse.get_pos()[1]
        if pygame.mouse.get_pressed()[0]:
            triggerButton = pygame.draw.rect(self.screen, (0, 0, 255), (self.myMouseX, self.myMouseY, 1, 1))
            if triggerButton.colliderect(self.rectForfps60Logo):
                return True 
        
    def get120Fps(self):
        self.myMouseX = pygame.mouse.get_pos()[0]
        self.myMouseY = pygame.mouse.get_pos()[1]
        if pygame.mouse.get_pressed()[0]:
            triggerButton = pygame.draw.rect(self.screen, (0, 0, 255), (self.myMouseX, self.myMouseY, 1, 1))
            if triggerButton.colliderect(self.rectForfps120Logo):
                return True

    def get144Fps(self):
        self.myMouseX = pygame.mouse.get_pos()[0]
        self.myMouseY = pygame.mouse.get_pos()[1]
        if pygame.mouse.get_pressed()[0]:
            triggerButton = pygame.draw.rect(self.screen, (0, 0, 255), (self.myMouseX, self.myMouseY, 1, 1))
            if triggerButton.colliderect(self.rectForfps144Logo):
                return True 

    def get165Fps(self):
        self.myMouseX = pygame.mouse.get_pos()[0]
        self.myMouseY = pygame.mouse.get_pos()[1]
        if pygame.mouse.get_pressed()[0]:
            triggerButton = pygame.draw.rect(self.screen, (0, 0, 255), (self.myMouseX, self.myMouseY, 1, 1))
            if triggerButton.colliderect(self.rectForfps165Logo):
                return True

    def get240Fps(self):
        self.myMouseX = pygame.mouse.get_pos()[0]
        self.myMouseY = pygame.mouse.get_pos()[1]
        if pygame.mouse.get_pressed()[0]:
            triggerButton = pygame.draw.rect(self.screen, (0, 0, 255), (self.myMouseX, self.myMouseY, 1, 1))
            if triggerButton.colliderect(self.rectForfps240Logo):
                return True

    def getUnlimitedFps(self):
        self.myMouseX = pygame.mouse.get_pos()[0]
        self.myMouseY = pygame.mouse.get_pos()[1]
        if pygame.mouse.get_pressed()[0]:
            triggerButton = pygame.draw.rect(self.screen, (0, 0, 255), (self.myMouseX, self.myMouseY, 1, 1))
            if triggerButton.colliderect(self.rectForUnlimitedLogo):
                return True 

    def getFpsOn(self):
        self.myMouseX = pygame.mouse.get_pos()[0]
        self.myMouseY = pygame.mouse.get_pos()[1]
        if pygame.mouse.get_pressed()[0]:
            triggerButton = pygame.draw.rect(self.screen, (0, 0, 255), (self.myMouseX, self.myMouseY, 1, 1))
            if triggerButton.colliderect(self.rectForOnLogo):
                return True 

    def getFpsOff(self):
        self.myMouseX = pygame.mouse.get_pos()[0]
        self.myMouseY = pygame.mouse.get_pos()[1]
        if pygame.mouse.get_pressed()[0]:
            triggerButton = pygame.draw.rect(self.screen, (0, 0, 255), (self.myMouseX, self.myMouseY, 1, 1))
            if triggerButton.colliderect(self.rectForOffLogo):
                return True 

    def displayFps(self, frames):
        font = pygame.font.SysFont("Arial", 24)
        fpsText = f"FPS: {int(frames)}"
        fpsSurface = font.render(fpsText, True, (0, 255, 0))
        self.screen.blit(fpsSurface, (700, 10))

    def isBackButtonClick(self):
        myMouseX = pygame.mouse.get_pos()[0]
        myMouseY = pygame.mouse.get_pos()[1]
        if pygame.mouse.get_pressed()[0]:
            triggerButton1 = pygame.draw.rect(self.screen, (0,0,0), (myMouseX, myMouseY, 1,1))
            if triggerButton1.colliderect(self.rectBackButton):
                return True