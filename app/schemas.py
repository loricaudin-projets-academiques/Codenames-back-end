from typing import List
from pydantic import BaseModel
import datetime
from enum import Enum

class CardType(str, Enum):
    KEYCARD = "KEYCARD"
    AGENTCARD = "AGENTCARD"
    ASSASSINGCARD = "ASSASSINGCARD"

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: str | None = None

class User(BaseModel):
    username: str

class UserInDB(User):
    hashed_password: str

class UserPersonalInfo(User):
    password: str

class UserResponse(BaseModel):
    username: str
    hashed_password: str

class Word(BaseModel):
    word: str

class CardDisplayed(BaseModel):
    word: str

class CardInDb(CardDisplayed):
    type: CardType
    gamemodel: int

class GameModel(BaseModel):
    id_gamemodel: int
    title: str | None
    username: str
    creation_date: datetime.date

class Card(BaseModel):
    id_card: int
    word: str
    type: CardType
    gamemodel: int
    id_association: int | None

class Game(BaseModel):
    id_game: int
    id_gamemodel: int
    username: str
    nb_rounds: int
    date: datetime.date
    won: int

class Association(BaseModel):
    id_gamemodel: int
    key_word: str

class AssociationInDB(Association):
    id_association: int

class AssociationWithCount(AssociationInDB):
    count: int

class AssociationWithCards(AssociationInDB):
    cards: list[CardDisplayed]

class GameModelWithCards(GameModel):
    cards: list[CardDisplayed]

class GameModelWithCardsVisible(GameModel):
    cards: list[CardInDb]

class Game(BaseModel):
    username: str
    id_gamemodel: int
    nb_rounds: int
    won: bool
    
class History(BaseModel):
    username: str
    date: datetime.date
    id_game: int
    id_gamemodel: int
    nb_rounds: int
    won: bool
    score: int
    cards: list[CardDisplayed]
    associations: list[AssociationWithCards]
