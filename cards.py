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

def hand_score(hand):
    total = 0
    aces = 0
    for card in hand:
        total += card_value(card)
        if card[0] == "A":
            aces += 1
    while total > 21 and aces > 0:
        total = total - 10
        aces = aces - 1
    return total

def is_natural(hand):
    return (len(hand) == 2) and (hand_score(hand) == 21)

# Test area
if __name__ == "__main__":
    # make_deck()
    print(len(make_deck()))

    # card_value(card)
    print(card_value(("K", "heart")))
    print(card_value(("A", "spade")))
    print(card_value(("7", "club")))

    # hand_score(hand)
    print(hand_score([("A", "spade"), ("9", "heart")]))
    print(hand_score([("A", "spade"), ("9", "heart"), ("Q", "heart")]))
    print(hand_score([("A", "spade"), ("9", "heart"), ("5", "club")]))

    # is_natural(hand)
    print(is_natural([("A", "spade"), ("K", "heart")]))
    print(is_natural([("10", "club"), ("5", "heart"), ("6", "spade")]))
    print(is_natural([("10", "club"), ("9", "heart")]))