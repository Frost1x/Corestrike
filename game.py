import pygame
from menu import Menu
from gameMode import GameMode
from flickMode import flick

running = True
gameMode = False
gameStart = False
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Corestrike")
pygame.init()
modeFlick = flick(screen)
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
        playGame.drawGameMode()
        if playGame.isFlickModeClick() == True:
            gameStart = True 
        playGame.drawFlickMode()
        if gameStart == True:
            modeFlick.playFlick()


    pygame.display.flip()      
    pygame.display.update()
pygame.quit()


