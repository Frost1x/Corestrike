import pygame

class matchHistory:
    def __init__(self, screen):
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
        self.historySurfaceFont = pygame.font.SysFont("Arial", 36)
        #self.historyTextSurface = self.historySurfaceFont.render()
        #self.historyRect = self.historyTextSurface.get_rect()

def displayHistory(self):
    self.screen.fill((0, 0, 0))

