import pygame
import datetime
from menu import Menu
from gameMode import GameMode
from flickMode import flick
from gameOver import gameover
from setting import Settings
from dataBase import database
from gameStatistics import Stats 
from gameMatchHistory import matchHistory
running = True
gameMode = False
gameStart = False
gameSetting = False 
gameStats = False 
gameHistory = False 
fpsOn = False
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Corestrike")
pygame.init()
modeFlick = flick(screen)
play = Menu(screen)
playGame = GameMode(screen)
displaySetting = Settings(screen)
db = database(0, 0, 0)
clock = pygame.time.Clock()
todayTime = ""
matchSave = False 
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    fps = clock.tick(60)
    if gameSetting == True:
        displaySetting.displaySettings()
        displaySetting.drawSettings()
        if displaySetting.getFpsOn() == True and fpsOn == False:
            fpsOn = True
        elif displaySetting.getFpsOff():
            fpsOn = False
        elif fpsOn == True:
            displaySetting.displayFps(fps)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           
        elif displaySetting.get30Fps() == True:
            fps = clock.tick(30)
        elif displaySetting.get60Fps() == True:
            fps = clock.tick(60)
        elif displaySetting.get120Fps() == True:
            fps = clock.tick(120)
        elif displaySetting.get144Fps() == True:
            fps = clock.tick(144)
        elif displaySetting.get165Fps() == True:
            fps = clock.tick(165)
        elif displaySetting.get240Fps() == True:
            fps = clock.tick(240)
        elif displaySetting.getUnlimitedFps() == True:
            fps = clock.tick()
    elif gameMode == False and gameStats == False and gameHistory == False :
        play.draw()
        play.isClick()
        if play.isClick() == True:
            gameMode = True
        elif play.isSettingsClick() == True:
            gameSetting = True 
        elif play.isStatsClick() == True:
            gameStats = True
        elif play.isMatchHistoryClick() == True:
            gameHistory = True 
    elif gameMode == True:
        playGame.drawGameMode()
        if playGame.isFlickModeClick() == True:
            gameStart = True 
        playGame.drawFlickMode()
        if gameStart == True:
            if modeFlick.playFlick() == True:
                todayTime = datetime.datetime.now()
                db = database(modeFlick.getHits(), modeFlick.getAccuracy(), todayTime)
                if matchSave == False:
                    db.saveGameHistory()
                    matchSave = True 
                db.saveHighestHits()
                db.saveHighestAccuracy()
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
    elif gameStats == True:
        highestHits = db.getHighestHits()
        highestAccuracy = db.getHighestAccuracy()
        stat = Stats(screen, highestHits, highestAccuracy)
        stat.checkReturnHome()
        stat.drawStats()
    elif gameHistory == True:
        history = matchHistory(screen, db.getSessionHistory())
        history.thumbPos(event)
        #history.displayMatchHistory()
        history.updateThumbPos()
        history.scrollBar()
    pygame.display.flip()      
    pygame.display.update()
pygame.quit()
