import pygame
from cards import make_deck, hand_score, is_natural, suits, ranks
from webcam import get_frame, open_cam

pygame.init()

font = pygame.font.SysFont("arial", 30)
big_font = pygame.font.SysFont("arial", 80, bold = True)

screen = pygame.display.set_mode((1000, 700))

running = True

clock = pygame.time.Clock()

suit_names = {"heart": "Hearts", "diamond": "Tiles", "club": "Clovers", "spade": "Pikes"}
rank_names = {"J": "Jack", "Q": "Queen", "K": "King"}

card_images = {}
for suit in suits:
    for rank in ranks:
        path = f"assets/cards/{suit_names[suit]}_{rank_names.get(rank, rank)}_white.png"
        img = pygame.image.load(path).convert_alpha()
        img = pygame.transform.scale(img, (100, 150))
        card_images[(rank, suit)] = img

def draw_card(card, x, y):
    screen.blit(card_images[card], (x, y))

def card_back(x, y):
    pygame.draw.rect(screen, "white", (x, y, 100, 150), border_radius = 8)
    pygame.draw.rect(screen, (150, 20, 20), (x + 5, y + 5, 90, 140), border_radius = 8)
    v = big_font.render("V", True, (230, 190, 60))
    v_rect = v.get_rect(center = (x + 50, y + 75))
    screen.blit(v, v_rect)

def textdraw(text, x, y, color, alpha=255, scale=3):
    pic = font.render(text, False, color)
    pic = pygame.transform.scale(pic, (pic.get_width() * scale, pic.get_height() * scale))
    pic.set_alpha(alpha)
    rect = pic.get_rect(center=(x, y))
    
    black_border = font.render(text, False, "black")
    black_border = pygame.transform.scale(black_border, (black_border.get_width() * scale, black_border.get_height() * scale))
    black_border.set_alpha(alpha)
    
    for dx in (-scale, 0, scale):
        for dy in (-scale, 0, scale):
            screen.blit(black_border, (rect.x + dx, rect.y + dy))

    screen.blit(pic, rect)


hit_button = pygame.Rect(750, 370, 200, 60)
stand_button = pygame.Rect(750, 460, 200, 60)
surrender_button = pygame.Rect(750, 550, 200, 60)
pawn_button = pygame.Rect(350, 360, 300, 60)
photo_button = pygame.Rect(350, 600, 300, 60)

deck = make_deck()
player = []
dealer = []

current = "menu"

chips = 500
bet = 50

cam = None
snapshot = None
snap_pic = None

pay_txt = ""
pay_time = 0

def new_round():
    global player, dealer, current, bet
    player = []
    dealer = []
    current = "betting"
    if bet > chips:
        bet = chips

def deal():
    global deck, player, dealer, current, chips
    deck = make_deck()
    player = []
    dealer = []

    player.append(deck.pop())
    player.append(deck.pop())
    dealer.append(deck.pop())
    dealer.append(deck.pop())

    current = "player_turn"

    if is_natural(player) and not is_natural(dealer):
        current = "blackjack"
        chips += (bet + (bet // 2))
    elif not is_natural(player) and is_natural(dealer):
        current = "lose"
        chips -= bet
    elif is_natural(player) and is_natural(dealer):
        current = "push"

play_button = pygame.Rect(350, 400, 300, 60)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if (event.key == pygame.K_r) and (current != "player_turn") and (current != "pawn_shop") and (current != "capture") and (current != "betting"):
                if chips <= 0:
                    current = "pawn_shop"
                else:
                    new_round()
            if current == "betting":
                if event.key == pygame.K_UP:
                    bet = min(bet + 5, chips)
                elif event.key == pygame.K_DOWN:
                    bet = max(bet - 5, 5)
            
            if (current == "betting") and (event.key == pygame.K_RETURN):
                deal()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if (hit_button.collidepoint(event.pos) == True) and (current == "player_turn"):
                player.append(deck.pop())
                if (hand_score(player) > 21):
                    current = "busted"
                    chips -= bet
            if (stand_button.collidepoint(event.pos) == True) and (current == "player_turn"):
                current = "dealer_turn"
                while (hand_score(dealer) < 17):
                    dealer.append(deck.pop())

                if (hand_score(dealer) > 21):
                    current = "win"
                    chips += bet
                elif (hand_score(dealer)) > (hand_score(player)):
                    current = "lose"
                    chips -= bet
                elif (hand_score(dealer)) < (hand_score(player)):
                    current = "win"
                    chips += bet
                else:
                    current = "push"
            if (pawn_button.collidepoint(event.pos) == True) and (current == "pawn_shop"):
                current = "capture"
                cam = open_cam()
            if (surrender_button.collidepoint(event.pos) == True) and (current == "player_turn") and (len(player) == 2):
                current = "surrender"
                chips -= (bet // 2)
            if (photo_button.collidepoint(event.pos) == True) and (current == "capture"):
                price = 50
                if (cam is not None):
                    snapshot = get_frame(cam)
                    if (snapshot is not None):
                        snap_pic = pygame.image.frombuffer(snapshot.tobytes(), (640, 480), "BGR")
                        snap_pic = pygame.transform.scale(snap_pic, (200, 150))
                        price = int(snapshot.mean())
                    cam.release()
                    cam = None
                chips += price
                pay_txt = f"VINNY PAYS {price} CHIPS"
                pay_time = 180
                new_round()
            
            if (play_button.collidepoint(event.pos) == True) and current == "menu":
                new_round()

    screen.fill((20, 90, 40))

    if current != "betting":
        pygame.draw.rect(screen, "white", hit_button)
        hit_text = font.render("HIT!", True, (0, 0, 0))
        hit_center = hit_text.get_rect(center = (hit_button.center))
        screen.blit(hit_text, hit_center)

        pygame.draw.rect(screen, "white", stand_button)
        stand_text = font.render("STAND!", True, (0, 0, 0))
        stand_center = stand_text.get_rect(center = (stand_button.center))
        screen.blit(stand_text, stand_center)

    if current == "pawn_shop":
        pygame.draw.rect(screen, "white", pawn_button)
        pawn_text = font.render("PAWN SOMETHING !", True, (0, 0, 0))
        text_center = pawn_text.get_rect(center = (pawn_button.center))
        screen.blit(pawn_text, text_center)

    for i in range(len(player)):
        draw_card(player[i], (100 + (i * 110)), 470)

    for i in range(len(dealer)):
        if i == 1 and current == "player_turn":
            card_back((100 + (i * 110)), 60)
        else:
            draw_card(dealer[i], (100 + (i * 110)), 60)

    score_font = font.render(f"Your Score: {hand_score(player)}", True, (255, 255, 255))
    screen.blit(score_font, (100, 420))

    chips_font = font.render(f"Chips: {chips}", True, (255, 255, 255))
    screen.blit(chips_font, (100, 370))

    if current == "busted":
        textdraw("BUSTED !", 500, 300, "red", scale = 3)
    elif current == "win":
        textdraw("YOU WON !", 500, 300, "green", scale = 3)
    elif current == "lose":
        textdraw("DEALER WON !", 500, 300, "white", scale = 3)
    elif current == "push":
        textdraw("PUSH !", 500, 300, "yellow", scale = 3)
    elif current == "pawn_shop":
        textdraw("OUT OF CHIPS!! WHAT CAN YOU PAWN ?", 500, 300, "orange", scale = 1)
    
    if current == "blackjack":
        textdraw("BLACKJACK !", 500, 300, "pink", scale = 3)
    elif current == "surrender":
        textdraw("YOU SURRENDERED !", 500, 300, "red", scale = 3)
    elif current == "capture":
        textdraw("HOLD UP SOMETHING TO CAPTURE", 500, 300, "white", scale = 2)

    if (current == "player_turn") and (len(player) == 2):
        pygame.draw.rect(screen, "white", surrender_button)
        surrender_text = font.render("SURRENDER", True, (0, 0, 0))
        surrender_center = surrender_text.get_rect(center = (surrender_button.center))
        screen.blit(surrender_text, surrender_center)

    if current == "capture":
        pygame.draw.rect(screen, "white", photo_button)
        photo_text = font.render("TAKE PHOTO", True, (0, 0, 0))
        photo_center = photo_text.get_rect(center = (photo_button.center))
        screen.blit(photo_text, photo_center)

        if cam is not None:
            frame = get_frame(cam)
            if frame is not None:
                cam_pic = pygame.image.frombuffer(frame.tobytes(), (640, 480), "BGR")
                cam_pic = pygame.transform.scale(cam_pic, (320, 240))
                screen.blit(cam_pic, (340, 30))

    if snap_pic is not None:
        pygame.draw.rect(screen, "white", (700, 60, 220, 200))
        screen.blit(snap_pic, (710, 70))

    if (pay_time > 0):
        textdraw(pay_txt, 500, 340, "yellow", scale = 2)
        pay_time -= 1

    bet_font = font.render(f"Bet: {bet}", True, (255, 255, 255))
    screen.blit(bet_font, (100, 330))

    if current == "betting":
        textdraw("PLACE YOUR BET", 500, 300, "white", scale = 3)
        textdraw("UP / DOWN to change, ENTER to deal", 500, 360, "white", scale = 1)

    if (current == "menu"):
        screen.fill((15, 40, 20))
        textdraw("LUCKY VINNY'S", 500, 300, "white", scale = 3)
        pygame.draw.rect(screen, "white", play_button)
        play_text = font.render("PLAY!", True, (0, 0, 0))
        play_center = play_text.get_rect(center = (play_button.center))
        screen.blit(play_text, play_center)

    pygame.display.flip()

    clock.tick(60)

if cam is not None:
    cam.release()
pygame.quit()