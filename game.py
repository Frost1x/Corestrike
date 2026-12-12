import pygame
from menu import Menu
from gameMode import GameMode
from flickMode import flick

running = True
gameMode = False
gameHaveNotStart = False
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Corestrike")
pygame.init()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if gameMode == False:
            play = Menu(screen)
            play.draw()
            play.isClick()
            if play.isClick() == True:
                gameMode = True
        elif gameMode == True:
            playGame = GameMode(screen)
            if playGame.flickMode() == True:
                modeFlick = flick(screen)
                modeFlick.playFlick()
                gameMode = False
            if gameMode == True:
                playGame.drawGameMode()

    pygame.display.flip()      
    pygame.display.update()
pygame.quit()