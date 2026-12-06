import pygame

pygame.init()

font = pygame.font.SysFont("arial", 30)

screen = pygame.display.set_mode((1000, 700))

running = True

clock = pygame.time.Clock()

def draw_card(card, x, y):
    rank, suit = card
    if suit in ["heart", "diamond"]:
        color = (200, 30, 30)
    else:
        color = (0, 0, 0)

    pygame.draw.rect(screen, (255, 255, 255), (x, y, 100, 150))
    pygame.draw.rect(screen, (0, 0, 0), (x, y, 100, 150), 3)

    rank_text = font.render(rank, True, color)
    suit_text = font.render(suit, True, color)
    screen.blit(rank_text, (x + 8, y + 8))
    screen.blit(suit_text, (x + 8, y + 45))

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((20, 90, 40))

    draw_card(("K", "heart"), 100, 100)

    pygame.display.flip()

    clock.tick(60)
    
pygame.quit()