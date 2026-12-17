import pygame
from menu import Menu
from gameMode import GameMode
from flickMode import flick
from gameOver import gameover
from setting import Settings
running = True
gameMode = False
gameStart = False
gameSetting = False 
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Corestrike")
pygame.init()
modeFlick = flick(screen)
play = Menu(screen)
playGame = GameMode(screen)
displaySetting = Settings(screen)
clock = pygame.time.Clock()
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    fps = clock.tick(60)
    if gameSetting == True:
        displaySetting.displaySettings()
        displaySetting.drawSettings()
        if displaySetting.get120Fps() == True:
            fps = clock.tick(120)
    elif gameMode == False:
        play.draw()
        play.isClick()
        if play.isClick() == True:
            gameMode = True
        elif play.isSettingsClick() == True:
            gameSetting = True 
    elif gameMode == True:
        playGame.drawGameMode()
        if playGame.isFlickModeClick() == True:
            gameStart = True 
        playGame.drawFlickMode()
        if gameStart == True:
            if modeFlick.playFlick() == True:
                gameOverScene = gameover(screen, modeFlick.getShots(), modeFlick.getHits(), modeFlick.getMiss())
                if gameOverScene.checkReturnHomeOrPlayAgain() == True:
                    modeFlick = flick(screen)
                    modeFlick.playFlick()
                elif gameOverScene.checkReturnHomeOrPlayAgain() == False:
                    gameMode = False
                    gameStart = False
                    modeFlick = flick(screen)
                if gameMode == True:
                    gameOverScene.drawGameOver()
    pygame.display.flip()      
    pygame.display.update()
pygame.quit()
