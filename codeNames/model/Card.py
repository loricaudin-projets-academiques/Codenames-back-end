from CardType import CardType

class Card:

    def __init__(self, word: str, type: CardType):
        self.word = word
        self.revealed = False
        self.type = type