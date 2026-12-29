import pygame 

#make a track bar
#make a scroll bar 
#if user scrolls dowm, scrollbars goes down
#if user scrolls up, scrollbars goes up 
pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
scrollbarX = 785
scrollbarY = 0 
scrollBarWidth = 15 
scrollBarHeight = 900
clock = pygame.time.Clock()
changeScrollBarY = 50
running = True 
dragging = False 
scrollOffSet = 0
scrollBarTouchingX = False
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False 
        track = pygame.Rect(scrollbarX, scrollbarY, scrollBarWidth, scrollBarHeight)
        scrollBar = pygame.Rect(785,changeScrollBarY,15,200)
        screen.fill((30, 30, 30))
        pygame.draw.rect(screen, (65, 65, 65), track)
        pygame.draw.rect(screen, (211, 211, 211), scrollBar)
        y = 12
        for i in range(24):
            historySurfaceFont = pygame.font.SysFont("Arial", 25)
            matchHistoryTextSurface = historySurfaceFont.render("Testing", True, (255,0, 0))
            matchHistoryRect = matchHistoryTextSurface.get_rect()
            matchHistoryRect.center = (370, y - scrollOffSet)
            screen.blit(matchHistoryTextSurface, matchHistoryRect)
            y += 30
        myMouseX = pygame.mouse.get_pos()[0]
        myMouseY = pygame.mouse.get_pos()[1]
        if event.type == pygame.MOUSEBUTTONDOWN:
            if pygame.mouse.get_pressed()[0] and dragging == False: #click-drag scroll
                dragging = True 
                triggerButton1 = pygame.draw.rect(screen, (0,0,0), (myMouseX, myMouseY, 1,1))
                if triggerButton1.colliderect(scrollBar) and dragging == True:
                    changeScrollBarY += 30
        elif event.type == pygame.MOUSEBUTTONUP:
            dragging = False
        elif event.type == pygame.MOUSEWHEEL:
            if event.y < 0:
                changeScrollBarY += 20
                if changeScrollBarY > 400:
                    changeScrollBarY = 400
                else:
                    scrollOffSet += 30
            elif event.y > 0:
                changeScrollBarY -= 20
                if changeScrollBarY < 0:
                    changeScrollBarY = 0 
                else:
                    scrollOffSet -= 30 
    pygame.display.flip()
    clock.tick(60)

pygame.quit()