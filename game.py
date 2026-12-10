import pygame
from menu import Menu

running = True
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Aim Trainer")
pygame.init()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        play = Menu(screen)
        play.draw()
        play.isClick()
    pygame.display.flip()      
    pygame.display.update()
pygame.quit()