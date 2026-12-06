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

def card_value(card):
    rank = card[0]
    if rank in ["J", "Q", "K"]:
        return 10
    elif rank == "A":
        return 11
    else:
        return int(rank)

if __name__ == "__main__":
    print(len(make_deck()))

    print(card_value(("K", "heart")))
    print(card_value(("A", "spade")))
    print(card_value(("7", "club")))  