import pygame
from cards import make_deck, hand_score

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

deck = make_deck()
player = []
dealer = []

player.append(deck.pop())
player.append(deck.pop())
dealer.append(deck.pop())
dealer.append(deck.pop())

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((20, 90, 40))

    for i in range(len(player)):
        draw_card(player[i], (100 + (i * 110)), 450)

    for i in range(len(dealer)):
        if i == 1:
            pygame.draw.rect(screen, (150, 20, 20), (210, 100, 100, 150))
        else:
            draw_card(dealer[i], (100 + (i * 110)), 100)

    pygame.display.flip()

    clock.tick(60)
    
pygame.quit()