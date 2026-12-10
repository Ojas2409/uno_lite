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
    players = [Player("Player 1"), Player("Player 2")]

    #Give players a hand of 7 cards
    for i in range(7):
        for p in players:
            p.draw_from(deck)

    # Start a discard pile
    first_card = deck.draw()
    discard_pile = [first_card]

    #Initialises the players
    current_player = 0
    winner = None

    #Start the main loop
    while winner is None:
        player = players[current_player]
        top_card = discard_pile[-1]

        #Print info about the current turn
        print("-" * 40)
        print(f"It is {player.name}'s turn.")
        print(f"Top card: {top_card}")
        print("Your hand:")
        player.show_hand()

        #start individual player loop
        turn_over = False
        while not turn_over:
            choice = input("Choose: (P)lay, (D)raw, (Q)uit: ").lower()
            if choice == "p":
                if not player.hand:
                    print("You have no more cards!")
                    continue
            try:
                idx = int(input("Select a card to play (e.g 0, 1, 2): "))
            except ValueError:
                print("Invalid input. Please enter a number.")
                continue
            if idx < 0 or idx >= len(player.hand):
                print("Invalid card index. Please try again.")
                continue
            chosen_card = player.hand[idx]


            elif choice == "d":
                card = player.draw_from(deck)
                if card is None:
                    print("Deck is empty. Cannot draw a card.")
                else:
                    print(f"{player} draws {card}.")
                    #Turn over after drawing a card.
                    turn_over = True
            elif choice == "q":
                print("Game ended by user.")
                return
            else:
                print("Please type (P)lay, (D)raw or (Q)uit.")