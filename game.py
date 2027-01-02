import pygame
import datetime
from menu import Menu
from Modes.gameMode import GameMode
from Modes.flickMode import flick
from Modes.gameOver import gameover
from Screens.setting import Settings
from Database.dataBase import database
from Screens.gameStatistics import Stats 
from History.gameMatchHistory import matchHistory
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
db = database(0, 0, 0, 0, 0)
history = matchHistory(screen, db.getSessionHistory())
clock = pygame.time.Clock()
todayTime = ""
matchSave = False 
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    fps = clock.tick(60)
    if gameSetting == True:
        if displaySetting.isBackButtonClick() == True:
            screen.fill((0, 0, 0))
            gameSetting = False
        else:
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
    elif gameMode == False and gameStats == False and gameHistory == False and gameSetting == False:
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
                db = database(modeFlick.getHits(), modeFlick.getMiss() ,modeFlick.getAccuracy(), modeFlick.getReactionTime() ,todayTime)
                if matchSave == False:
                    db.saveGameHistory()
                    matchSave = True 
                db.saveHighestHits()
                db.saveHighestAccuracy()
                print(db.getSessionHistory) #prints session history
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
        db = database(0, 0)
        highestHits = db.getHighestHits()
        highestAccuracy = db.getHighestAccuracy()
        highestReactionTime = db.getLowestReactionTIme()
        lowestMiss = db.getMiss()
        stat = Stats(screen, highestHits, lowestMiss ,highestAccuracy ,highestReactionTime)
        if stat.checkReturnHome() == True:
            gameMode = False 
            gameStart = False 
            gameStats = False
            gameHistory = False
        else:
            stat.drawStats()
    elif gameHistory == True:
        history.displayMatchHistory(event)
    pygame.display.flip()      
    pygame.display.update()
pygame.quit()