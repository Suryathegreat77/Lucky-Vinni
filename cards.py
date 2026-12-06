import random

suits = ["heart",  "diamond", "club", "spade"]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

def make_deck():
    deck = []
    for suit in suits:
        for rank in ranks:
            card = (rank, suit)
            deck.append(card)
    random.shuffle(deck)
    return deck

print(len(make_deck()))