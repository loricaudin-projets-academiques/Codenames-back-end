from random import shuffle
from Card import Card

class StackOfCards:

    def __init__(self) -> None:
        self.stack: list[Card] = []
        self.shuffleCards()
    
    def shuffleCards(self) -> None:
        shuffle(self.stack)
    
    def distributeCards(self, nbCards: int) -> "list[Card]":
        assert len(self.stack) >= nbCards

        listCards: list[Card] = []
        for _ in range(nbCards):
            listCards.append(self.stack.pop(0))
        
        return listCards