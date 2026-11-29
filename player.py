"""player.py"""

class Player:
    """Class representing a player in the game"""
    def __init__(self, name
        self.name = name
        self.hand = []

        def draw_from(self,deck):
        """Draws a card from the given deck and adds it to the player's hand"""
            card = deck.draw()
            if card is not None:
                self.hand.append(card)
            return card

        def show_hand(self):
            if not self.hand:
                print("  (No cards in hand)")
                return
            for i, card in enumerate(self.hand):
                print(f"  {i}: {card}")


    