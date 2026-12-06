import pygame

pygame.init()

font = pygame.font.SysFont("arial", 30)

screen = pygame.display.set_mode((1000, 700))

running = True

clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((20, 90, 40))

    pygame.display.flip()

    clock.tick(60)
    
pygame.quit()