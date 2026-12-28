import pygame

class matchHistory:
    def __init__(self, screen, matchHistory):
        self.screen = screen
        self.matchHistory = matchHistory
        self.contentHeight = 2000
        self.scrollY = 0
        self.scrollBarX = 760
        self.scrollBarY = 50
        self.scrollBarWidth = 15 
        self.scrollBarHeight = 500 
        self.track = pygame.Rect(self.scrollBarX, self.scrollBarY, self.scrollBarWidth, self.scrollBarHeight)
        self.thumbHeight = max(30, self.scrollBarHeight * 600 // self.contentHeight)
        self.thumbY = self.scrollBarY
        self.dragging = False 
        self.dragOffset = 0
        self.scrollRange = 0
        self.thumbRange = 0 
        self.historySurfaceFont = pygame.font.SysFont("Arial", 25)
       

    def thumbPos(self, event):
        self.screen.fill((0, 0, 0))
        #Mouse wheel scrolling
        if event.type == pygame.MOUSEWHEEL:
            self.scrollY -= event.y * 30 
            self.scrollY = max(0, min(self.scrollY, self.contentHeight - 600))
        #Mouse click
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                thumb = pygame.Rect(self.scrollBarX, self.thumbY, self.scrollBarWidth, self.thumbHeight)

            if thumb.collidepoint(event.pos):
                self.dragging = True 
                self.dragOffset = event.pos[1] - self.thumbY 
            elif self.track.collidepoint(event.pos):
                if event.pos[1] < self.thumbY:
                    self.scrollY -= 600 // 2 
                else:
                    self.scrollY += 600 // 2  
                self.scrollY = max(0, min(self.scrollY, self.contentHeight - 600))

            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    self.dragging = False  

            #Drag scrollbar 
            if event.type == pygame.MOUSEMOTION and self.dragging:
                newThumbY = event.pos[1] - self.dragOffset 
                newThumbY = max(self.scrollY, min(newThumbY, self.scrollBarY + self.scrollBarHeight - self.thumbHeight))
                self.scrollRange = self.contentHeight - 600  
                self.thumbRange = self.scrollBarHeight - self.thumbHeight 

                self.scrollY = int((newThumbY - self.scrollBarY) / self.thumbRange * self.scrollRange)


    def updateThumbPos(self):
        self.scrollRange = self.contentHeight - 600
        self.thumbRange = self.scrollBarHeight - self.thumbHeight 
        if self.scrollRange > 0:
            self.thumbY = self.scrollBarY + int(self.scrollY / self.scrollRange * self.thumbRange)
        else:
            self.thumbY = self.scrollBarY

    def displayMatchHistory(self):
        y = 12
        for i in range(len(self.matchHistory)):
            self.matchHistoryTextSurface = self.historySurfaceFont.render(self.matchHistory[i], True, (255,0, 0))
            self.matchHistoryRect = self.matchHistoryTextSurface.get_rect()
            self.matchHistoryRect.center = (370, y)
            self.screen.blit(self.matchHistoryTextSurface, self.matchHistoryRect)
            y += 30
            
    def scrollBar(self):
        pygame.draw.rect(self.screen, (65, 65, 65), self.track)
        thumb = pygame.Rect(self.scrollBarX, self.thumbY, self.scrollBarWidth, self.scrollBarHeight)
        pygame.draw.rect(self.screen, (180, 180, 180), thumb, border_radius=6)