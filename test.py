import pygame 

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Aim Trainer")
clock = pygame.time.Clock()
running = True
x = 1
y = 5
while running:
    i = 0 
    while i < 10:
        y += 0.5
        i += 1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 255))
    targetRect = pygame.draw.rect(screen,(255, 0, 0), (x, y, 50, 50))

    pygame.display.update()
    clock.tick(60)
pygame.quit()