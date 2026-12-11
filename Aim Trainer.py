import pygame
from pygame_particles import Line, Particle, ParticleContainer, Circle, Square

from pygame_particles.examples import bubbles, smoke, sunflowers, triangles, white_cubes
import random
import time
pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Aim Trainer")
clock = pygame.time.Clock()
running = True 

targetX = random.randint(100, 700)

x = random.randint(200, 500)
y = random.randint(200, 500)

checkX = 0
checkY = 0

myMouseX = 0
myMouseY = 0
shotsOnFire = False

resume = False
start = False
gameMode = False

hits = 0
shots = 0
accuracy = 0
miss = 0

myTimer = pygame.USEREVENT + 1
timerIsUp = False

def my_cool_particle_color(particle, shape):
    if particle.state == 0:
        return "red"
    return 255 * (100 - particle.percent_completed) / 100, 0, 0


clock = pygame.time.Clock()
particles = ParticleContainer()

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == myTimer:
            timerIsUp = True
            shotsOnFire = False
            
        
        if pygame.mouse.get_pressed()[0] and timerIsUp == False:
            myMouseX = pygame.mouse.get_pos()[0]
            myMouseY = pygame.mouse.get_pos()[1]
            shotsOnFire = True

        if resume == False:
            if start == True:
                screen.fill((0,0, 255))
                targetRect = pygame.draw.rect(screen,(255, 0, 0), (x, y, 50, 50))

                if shotsOnFire == True: #FLICK gamemode
                    shotRect = pygame.draw.rect(screen, (0, 0, 255), (myMouseX, myMouseY, 1, 1))
                    if targetRect.colliderect(shotRect):
                        crosshair_cursor_strings = (   
                        "   XX   ",
                        "   XX   ",
                        "        ",
                        "XX XX XX",
                        "XX XX XX",
                        "        ",
                        "   XX   ",
                        "   XX   "
                        )

                        data, mask = pygame.cursors.compile(crosshair_cursor_strings, black='X', white='.', xor='o')
                        pygame.mouse.set_cursor((8, 8), (4, 4), data, mask)

                        my_cool_particle = Particle(
                        center_x=x,
                        center_y=y,
                        life_seconds=0.6,
                        fade_seconds=1,
                        speed=(1, 2),
                        shape_cls=Line,
                        size=(1, 1),
                        color=my_cool_particle_color,
                        width=3
                    )
                        particles.add(my_cool_particle)
                        hits += 1
                        shots += 0
                        myMouseX = 0 
                        myMouseY = 0 
                        shotsOnFire = False
                        x = random.randint(200, 500)
                        y = random.randint(200, 500)    
                    if pygame.mouse.get_pressed()[0]:
                        shots += 1
                        hits += 0  
                    else:
                        miss += 1
        #Resume
        keys = pygame.key.get_pressed()
        if keys[pygame.K_ESCAPE]:
            resume = True
        if resume == True:
            screen.fill((0,0, 0))
            buttonRect = pygame.draw.rect(screen, (255,0,0), (300,220, 100, 50))
        if resume == True:
            if pygame.mouse.get_pressed()[0]:
                buttonRect = pygame.draw.rect(screen, (0,0,0), (300,220, 100, 50))
                triggerButton = pygame.draw.rect(screen, (0,0,0), (myMouseX, myMouseY, 50,50))
                if triggerButton.colliderect(buttonRect):
                    resume = False
        #Start
        if start == False:
            #screen.fill((0,0, 0))

            logo = pygame.transform.scale(pygame.image.load("Aim train logo.png"), (100, 100))
            rectForLogo = pygame.Rect(300, 50, 100, 100)   
            screen.blit(logo, rectForLogo)

            playLogo = pygame.transform.scale(pygame.image.load("playbutton.png"), (100, 50))
            rectForPlayLogo = pygame.Rect(300, 170, 100, 50)
            screen.blit(playLogo, rectForPlayLogo)

            if pygame.mouse.get_pressed()[0]:
                triggerButton = pygame.draw.rect(screen, (0,0,0), (myMouseX, myMouseY, 1,1))
                if triggerButton.colliderect(rectForPlayLogo):
                    gameMode = True
                    
                    
        #game mode
        if gameMode == True: #Add a 60 sec timer
            pygame.time.set_timer(myTimer, 6000)
            
            screen.fill((0,0, 0))
            logo = pygame.transform.scale(pygame.image.load("Aim train logo.png"), (100, 100))

            rectForLogo = pygame.Rect(300, 50, 100, 100)
            screen.blit(logo, rectForLogo)

            flickLogo = pygame.transform.scale(pygame.image.load("flickbutton.png"), (100, 50))
            rectForFlickLogo = pygame.Rect(100, 170, 100, 50)
            screen.blit(flickLogo, rectForFlickLogo)

            if pygame.mouse.get_pressed()[0]:
                triggerButton1 = pygame.draw.rect(screen, (0,0,0), (myMouseX, myMouseY, 1,1))
                if triggerButton1.colliderect(rectForFlickLogo):
                    start = True
                    gameMode = False
        
        if timerIsUp == True: #TODO: high score saving into a file
            shotsOnFire = False
            screen.fill((0, 0, 0))
            playAgain = pygame.transform.scale(pygame.image.load("play again.png"), (100, 50))
            home = pygame.transform.scale(pygame.image.load("homebutton.png"), (100, 50))
            rectPlayAgain = pygame.Rect(320, 270, 100, 50)
            rectHome = pygame.Rect(320, 330, 100, 50)
            screen.blit(playAgain, rectPlayAgain)
            screen.blit(home ,rectHome)

            if pygame.mouse.get_pressed()[0]:
                myMouseX = pygame.mouse.get_pos()[0]
                myMouseY = pygame.mouse.get_pos()[1]
                triggerButton2 = pygame.draw.rect(screen, (0,0,0), (myMouseX, myMouseY, 1, 1))
                if triggerButton2.colliderect(rectPlayAgain):
                    start = True
                    timerIsUp = False
                if triggerButton2.colliderect(rectHome):
                    gameMode = True
                    timerIsUp = False

            if hits > 0 and shots > 0:
                accuracy = int(float((hits / shots) * 100))
            else:
                accuracy = 0

            with open("highest.txt", "r") as readHighestFile:
                readHighest = readHighestFile.readlines()
                if len(readHighest) == 0:
                    with open("highest.txt", "a") as writeHighestFile:
                        writeHighestFile.writelines(str(int(float(accuracy))))
                else:
                    if accuracy > int(readHighest[0]):
                        with open("highest.txt", "a") as writeHighestFile:
                            writeHighestFile.writelines(str(int(float(accuracy))))
            readHighestFile.close()
            
            accuracySurfaceFont = pygame.font.SysFont("Arial", 36)
            accuracyTextSurface = accuracySurfaceFont.render("Accuracy: " + str(int(accuracy)) + "%", True, (255, 0, 0))
            accuracyRect = accuracyTextSurface.get_rect() 
            accuracyRect.center = (370, 220)

            hitSurfaceFont = pygame.font.SysFont("Arial", 36)
            hitTextSurface = hitSurfaceFont.render("Hit: " + str(int(hits)), True, (255, 0, 0))
            hitRect = hitTextSurface.get_rect()
            hitRect.center = (370, 180)


            screen.blit(accuracyTextSurface, accuracyRect)
            screen.blit(hitTextSurface, hitRect)
    particles.draw(screen)
    pygame.display.flip()      
    pygame.display.update()

pygame.quit()





        