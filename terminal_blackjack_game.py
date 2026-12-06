from cards import make_deck, hand_score

deck = make_deck()
player = []
dealer = []

player.append(deck.pop())
player.append(deck.pop())
dealer.append(deck.pop())
dealer.append(deck.pop())

print("Your hand:", player)
print("Your score:", hand_score(player))

print(f"dealer's card: {dealer[0]}")

busted = False

while True:
    ask = input("hit or stand? : ")

    if ask == "hit":
        player.append(deck.pop())
        print("Your hand:", player)
        print("Your score:", hand_score(player))
        if hand_score(player) > 21:
            print("Busted!") 
            busted = True
            break
    elif ask == "stand":
        break

if not busted:
    while hand_score(dealer) < 17:
        dealer.append(deck.pop())

print(f"dealer's score: {hand_score(dealer)}")
print(f"dealer's hand: {dealer}")

if busted:
    print("dealer wins")    
elif hand_score(dealer) > 21:
    print("You win")
elif hand_score(player) > hand_score(dealer):
    print("Your win!")
elif hand_score(dealer) > hand_score(player):
    print("dealer win!")
else:
    print("tie")