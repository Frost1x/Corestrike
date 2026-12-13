import pygame
from menu import Menu
from gameMode import GameMode
from flickMode import flick
from gameOver import gameover

running = True
gameMode = False
gameStart = False

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Corestrike")
pygame.init()
modeFlick = flick(screen)
play = Menu(screen)
playGame = GameMode(screen)

currentShots = 0
currentHits = 0
currentMiss = 0
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if gameMode == False:
        play.draw()
        play.isClick()
        if play.isClick() == True:
            gameMode = True
    elif gameMode == True:
        playGame.drawGameMode()
        if playGame.isFlickModeClick() == True:
            gameStart = True 
        playGame.drawFlickMode()
        if gameStart == True:
            if modeFlick.playFlick() == True:
                gameOverScene = gameover(screen)
                if gameOverScene.checkReturnHomeOrPlayAgain() == True:
                    modeFlick = flick(screen)
                    modeFlick.playFlick()
                elif gameOverScene.checkReturnHomeOrPlayAgain() == False:
                    currentShots = modeFlick.getShots()
                    currentHits = modeFlick.getHits()
                    currentMiss = modeFlick.getMiss()
                    gameMode = False
                    gameStart = False
                    modeFlick = flick(screen)
                if gameMode == True:
                    gameOverScene.drawGameOver()
    pygame.display.flip()      
    pygame.display.update()
pygame.quit()


