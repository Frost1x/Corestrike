import pygame

class matchHistory:
    def __init__(self, screen, matchHistory):
        self.screen = screen
        self.matchHistory = matchHistory
        self.scrollbarX = 785
        self.scrollbarY = 0 
        self.scrollBarWidth = 15
        self.scrollBarHeight = 900
        self.changeScrollBarY = 50
        self.scrollOffSet = 0 
        self.track = pygame.Rect(self.scrollbarX, self.scrollbarY, self.scrollBarWidth, self.scrollBarHeight)
        self.scrollBar = pygame.Rect(785, self.changeScrollBarY, 15, 200)
        self.historySurfaceFont = pygame.font.SysFont("Arial", 25)


    def displayMatchHistory(self, event):
        self.screen.fill((0, 0, 0))
        pygame.draw.rect(self.screen, (65, 65, 65), self.track)
        pygame.draw.rect(self.screen, (211, 211, 211), self.scrollBar)
        y = 12
        for i in range(len(self.matchHistory)):
            self.matchHistoryTextSurface = self.historySurfaceFont.render(self.matchHistory[i], True, (255,0, 0))
            self.matchHistoryRect = self.matchHistoryTextSurface.get_rect()
            self.matchHistoryRect.center = (370, y - self.scrollOffSet)
            self.screen.blit(self.matchHistoryTextSurface, self.matchHistoryRect)
            y += 30 
        myMouseX = pygame.mouse.get_pos()[0]
        myMouseY = pygame.mouse.get_pos()[1]

        if event.type == pygame.MOUSEMOTION:
            if event.buttons[0] == 1 and event.rel[1] < 0:
                triggerButton1 = pygame.draw.rect(self.screen, (0,0,0), (myMouseX, myMouseY, 1,1))
                if triggerButton1.colliderect(self.scrollBar):
                    self.changeScrollBarY -= 20 
                    if self.changeScrollBarY < 0:
                        self.changeScrollBarY = 0 
                    else:
                        self.scrollOffSet -= 30 
            elif event.buttons[0] == 1 and event.rel[1] > 0:
                self.changeScrollBarY += 20 
                if self.changeScrollBarY > 400:
                    self.changeScrollBarY = 400 
                else:
                    self.scrollOffSet += 30
        if event.type == pygame.MOUSEWHEEL:
            if event.y < 0:
                self.changeScrollBarY += 20 
                if self.changeScrollBarY > 400:
                    self.changeScrollBarY = 400 
                else:
                    self.scrollOffSet += 30 
            elif event.y > 0:
                self.changeScrollBarY -= 20 
                if self.changeScrollBarY < 0:
                    self.changeScrollBarY = 0 
                else:
                    self.scrollOffSet -= 30 

        self.scrollBar.y = self.changeScrollBarY
 