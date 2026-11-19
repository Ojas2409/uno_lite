"""card.py"""

class Card:
    """Class to define card"""
    def __init__(self, colour, value):
        self.colour = colour
        self.value = value

        def matches(self_):
            """Returns true if the played card matches"""
            return(
                self.colour == other.colour or
                self.value == other.value
            )

        def__string__(self):
        return f"{self.colour} {self.value}"