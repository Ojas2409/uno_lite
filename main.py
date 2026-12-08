"""main.py"""
from deck import Deck
from player import Player

def main():
    """Set up the game loop"""
    print("UNO-Lite")
    print("First to get rid of their card wins.")

    # Create a deck
    deck = Deck()

    # Create players
    player = [Player("Player 1"), Player("Player 2")]
    
    #Give players a hand of 7 cards
    for i in range(7):
        for p in player:
            p.draw_from(deck)

    # Start a discard pile
    first_card = deck.draw()
    discard_pile = [first_card]

    #Initialises the players
    current_player = 0