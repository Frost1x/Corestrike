import pygame
from time import time
import random

class flick:
    def __init__(self, screen):
        self.screen = screen
        self.shots = 0
        self.hits = 0
        self.miss = 0
        self.accuracy = 0
        self.reactionTime = 0
        self.x = random.randint(200, 500)
        self.y = random.randint(200, 500)
        self.myMouseX = pygame.mouse.get_pos()[0]
        self.myMouseY = pygame.mouse.get_pos()[1]
        self.shotsOnFire = False
        self.startTime = time()
        self.timeReaction = time()
        
    def getShots(self):
        return self.shots

    def getHits(self):
        return self.hits

    def getMiss(self):
        return self.miss

    def getAccuracy(self):
        self.accuracy = int(float((self.hits / self.shots) * 100))
        return self.accuracy

    def getReactionTime(self):
        if self.hits == 0:
            return 0
        return self.reactionTime / self.hits * 1000
    
    def playFlick(self):
        if pygame.mouse.get_pressed()[0]:
            self.myMouseX = pygame.mouse.get_pos()[0]
            self.myMouseY = pygame.mouse.get_pos()[1]
            self.shotsOnFire = True

        self.screen.fill((0, 0, 255))
        targetRect = pygame.draw.rect(self.screen,(255, 0, 0), (self.x, self.y, 50, 50))
        if self.shotsOnFire == True:
            shotRect = pygame.draw.rect(self.screen, (0, 0, 255), (self.myMouseX, self.myMouseY, 1, 1))
            if targetRect.colliderect(shotRect):
                currentTimeReaction = time()
                finalTimeReaction = currentTimeReaction - self.timeReaction
                self.reactionTime += finalTimeReaction
                self.timeReaction = time()
                self.hits += 1
                self.shots += 0
                self.myMouseX = 0
                self.myMouseY = 0
                self.x = random.randint(200, 500)
                self.y = random.randint(200, 500)
            if pygame.mouse.get_pressed()[0]:
                self.shots += 1 
                self.hits += 0
            else:
                self.miss += 1 
       
            currentTime = time()
            elapsedTime = currentTime - self.startTime

            if elapsedTime >= 10:
                return True 
  
# shotRect = pygame.draw.rect(screen, (0, 0, 255), (myMouseX, myMouseY, 1, 1))
#                     if targetRect.colliderect(shotRect):
#                         crosshair_cursor_strings = (   
#                         "   XX   ",
#                         "   XX   ",
#                         "        ",
#                         "XX XX XX",
#                         "XX XX XX",
#                         "        ",
#                         "   XX   ",
#                         "   XX   "
#                         )

#                         data, mask = pygame.cursors.compile(crosshair_cursor_strings, black='X', white='.', xor='o')
#                         pygame.mouse.set_cursor((8, 8), (4, 4), data, mask)

#                         my_cool_particle = Particle(
#                         center_x=x,
#                         center_y=y,
#                         life_seconds=0.6,
#                         fade_seconds=1,
#                         speed=(1, 2),
#                         shape_cls=Line,
#                         size=(1, 1),
#                         color=my_cool_particle_color,
#                         width=3
#                     )
#                         particles.add(my_cool_particle)
#                         hits += 1
#                         shots += 0
#                         myMouseX = 0 
#                         myMouseY = 0 
#                         shotsOnFire = False
#                         x = random.randint(200, 500)
#                         y = random.randint(200, 500)    
#                     if pygame.mouse.get_pressed()[0]:
#                         shots += 1
#                         hits += 0  
#                     else:
#                         miss += 1