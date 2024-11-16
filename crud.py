import random
from typing import List

from sqlalchemy import and_
import schemas, models
from sqlalchemy.orm import Session
from datetime import datetime
from fastapi import HTTPException

def create_card(db: Session, card: schemas.CardInDb):
    db_card = models.Card(
        word = card.word,
        type = card.type,
        gamemodel = card.gamemodel
    )
    db.add(db_card)
    db.commit()
    db.refresh(db_card)
    return db_card

def create_game(db: Session, game:schemas.Game):
    db_game = models.Game(
        username = game.username,
        id_gamemodel = game.id_gamemodel,
        nb_rounds = game.nb_rounds,
        date = datetime.today().date(),
        won = game.won
    )
    db.add(db_game)
    db.commit()
    db.refresh(db_game)
    return db_game

def create_association(db: Session, association: schemas.AssociationInDB):
    db_association = models.Association(
        id_gamemodel = association.id_gamemodel,
        key_word = association.key_word,
    )
    try:
        get_game_model(db=db ,id_gamemodel=association.id_gamemodel)
    except:
        raise HTTPException(status_code=404, detail="GameModel not found")
    
    db.add(db_association)
    db.commit()
    db.refresh(db_association)
    return db_association

def get_association_by_id(db:Session, id_association:int):
    return db.query(models.Association).filter(models.Association.id_association == id_association).first()

def get_association(db:Session, gamemodel:int, key_word: str):
    return db.query(models.Association).filter(db.and_(models.Association.id_gamemodel == gamemodel,  models.Association.key_word == key_word)).first()

def get_user_by_id(db:Session, username:str):
    return db.query(models.User).filter(models.User.username == username).first()

def get_card(db: Session, gamemodel: int, word: str):
    return db.query(models.Card).filter(and_(models.Card.gamemodel == gamemodel, models.Card.word == word)).first()

def get_game_model(db: Session, id_gamemodel):
    try :
        return db.query(models.GameModel).filter(models.GameModel.id_gamemodel == id_gamemodel).first()
    except : 
        raise ValueError()
    
def get_associations_game_model(db: Session, id_gamemodel: int, show_cards: bool = False):
    try:
        associations = db.query(models.Association).filter(models.Association.id_gamemodel == id_gamemodel).all()
        return_list = []
        for asso in associations:
            if(show_cards):
                cards = get_cards_by_association(db=db, id_association=asso.id_association)
                return_list.append(schemas.AssociationWithCards(
                    id_association=asso.id_association,
                    key_word=asso.key_word,
                    id_gamemodel=asso.id_gamemodel,
                    cards=cards
                ))
            else:
                count = db.query(models.Card).filter(models.Card.id_association == asso.id_association).count()
                return_list.append(schemas.AssociationWithCount(
                    id_association=asso.id_association,
                    key_word=asso.key_word,
                    id_gamemodel=asso.id_gamemodel,
                    count=count
                ))
        return return_list
    except:
       raise ValueError()

def get_cards_by_association(db: Session, id_association: int):
    cards = db.query(models.Card).filter(models.Card.id_association == id_association).all()
    returned_cards = []
    for card in cards:
        returned_cards.append(schemas.CardDisplayed(
            word=card.word,
        ))
    return returned_cards

def set_association_card(db: Session, word, gamemodel, id_association):
    db.query(models.Card).filter(and_(models.Card.gamemodel == gamemodel, models.Card.word == word)).\
        update({"id_association": id_association}, synchronize_session='evaluate')
    db.commit()

def reset_cards_association(db: Session, id_association: int):
    db.query(models.Card).filter(models.Card.id_association == id_association).\
        update({"id_association": None}, synchronize_session="evaluate")
    db.commit()

def delete_association(db:Session, id_association:int) :
    db_association: schemas.Association = get_association_by_id(db=db, id_association=id_association)
    db.delete(db_association)
    db.commit()
    return db_association

def delete_user_by_id(db, username:str):
    db_user: schemas.Association = get_user_by_id(db=db, username=username)
    db.delete(db_user)
    db.commit()
    return db_user

def create_gamemodel(db: Session, username: str):
    gamemodel = models.GameModel(
        username = username,
        creation_date = datetime.now()
    )
    db.add(gamemodel)
    db.commit()
    words = get_words(db)
    cards = create_cards_from_words(db, words, gamemodel.id_gamemodel)
    gamemodel_with_cards = schemas.GameModelWithCardsVisible(
        id_gamemodel=gamemodel.id_gamemodel,
        title=gamemodel.title,
        username=gamemodel.username,
        creation_date=gamemodel.creation_date,
        cards=cards
    )
    return gamemodel_with_cards

def update_title_game_model(db: Session, id_gamemodel: int, title: str):
    db.query(models.GameModel).filter(models.GameModel.id_gamemodel == id_gamemodel).\
        update({"title": title}, synchronize_session='evaluate')
    db.commit()

def get_gamemodel(db: Session, id_gamemodel: int):
    return db.query(models.GameModel).filter(models.GameModel.id_gamemodel == id_gamemodel).first()

def get_words(db: Session):
    secure_random = random.SystemRandom()
    words = db.query(models.Word.word).all()
    secure_random.shuffle(words)
    selected_words = words[0:25]
    return selected_words

def create_cards_from_words(db: Session, words: List[schemas.Word], id_gamemodel: int):
    cards = []
    agents_remaining = 7
    assassing_assigned = False
    for word in words:
        if not assassing_assigned:
            card_type = "ASSASSINGCARD"
            assassing_assigned = True
        elif agents_remaining > 0:
            card_type = "AGENTCARD"
            agents_remaining -= 1
        else:
            card_type = "KEYCARD"
        card = schemas.CardInDb(
            word = word.word,
            type = card_type,
            gamemodel = id_gamemodel
        )
        create_card(db, card)
        cards.append(card)
    secure_random = random.SystemRandom()
    secure_random.shuffle(cards)
    return cards

def delete_cards_by_gamemodel(db: Session, id_gamemodel: int):
    cards = db.query(models.Card).filter(models.Card.gamemodel == id_gamemodel).all()
    for card in cards:
        db.delete(card)
    db.commit()

def delete_associations_by_gamemodel(db: Session, id_gamemodel: int):
    associations = db.query(models.Association).filter(models.Association.id_gamemodel == id_gamemodel).all()
    for association in associations:
        db.delete(association)
    db.commit()

def delete_gamemodel(db: Session, id_gamemodel: int):
    gamemodel = db.query(models.GameModel).filter(models.GameModel.id_gamemodel == id_gamemodel).first()
    db.delete(gamemodel)
    db.commit()

def get_gamemodel_cards(db: Session, id_gamemodel: int):
    gamemodel = db.query(models.GameModel).filter(models.GameModel.id_gamemodel == id_gamemodel).first()
    cards = db.query(models.Card).filter(models.Card.gamemodel == id_gamemodel).all()
    cards_words: list[schemas.CardDisplayed] = []
    for card in cards:
        cards_words.append(schemas.CardDisplayed(
            word = card.word
        ))
    secure_random = random.SystemRandom()
    secure_random.shuffle(cards_words)
    return schemas.GameModelWithCards(
        id_gamemodel = gamemodel.id_gamemodel,
        title = gamemodel.title,
        username = gamemodel.username,
        creation_date= gamemodel.creation_date,
        cards = cards_words
    )
    
def get_nb_game_by_username(db: Session, user: schemas.User) -> int:
    username: str = user.username
    nb_games = db.query(models.Game).filter(models.Game.username == username).count()
    return nb_games

def get_percentage_success_by_username(db: Session, user: schemas.User) -> int:
    username: str = user.username
    nb_success = db.query(models.Game).filter(models.Game.username == username and models.Game.won == 1).count()
    nb_failed = db.query(models.Game).filter(models.Game.username == username and models.Game.won == 0).count()
    if nb_success + nb_failed != 0:
        percentage_success = (nb_success * 100) // (nb_success + nb_failed)
    else:
        percentage_success = 0
    return percentage_success

def get_avg_nb_rounds_by_username(db: Session, user: schemas.User) -> int:
    username: str = user.username
    hist_games_user = db.query(models.Game).filter(models.Game.username == username and models.Game.won == 1).all()
    avg_nb_rounds = 0

    if len(hist_games_user) > 0:
        for history in hist_games_user:
            avg_nb_rounds = avg_nb_rounds + history.nb_rounds
        avg_nb_rounds = avg_nb_rounds // len(hist_games_user)

    return avg_nb_rounds

def create_history(db: Session, history: schemas.History):
    db_history = models.History(
        username = history.username,
        date = history.date,
        id_game = history.id_game,
        id_gamemodel = history.id_gamemodel,
        nb_rounds = history.nb_rounds,
        won = history.won,
        score = history.score,
        cards = history.cards,
        associations = history.associations
    )
    db.add(db_history)
    db.commit()
    db.refresh(db_history)
    return db_history

def get_history_by_id(db: Session, id_history: int):
    return db.query(models.History).filter(models.History.id_history == id_history).first()

def get_all_history(db: Session):
    return db.query(models.History).all()

def get_history_by_user(db: Session, username: str):
    return db.query(models.History).filter(models.History.username == username).all()

def delete_history_by_id(db: Session, id_history: int):
    history = db.query(models.History).filter(models.History.id_history == id_history).first()
    db.delete(history)
    db.commit()
    return history

def get_all_games(db: Session):
    return db.query(models.GameModel).all()

def delete_user(db: Session, user: schemas.User):
    history = get_history_by_user(db=db, username=user.username)
    for history_element in history:
        db.delete(history_element)
    games = db.query(models.Game).filter(models.Game.username == user.username)
    for game in games:
        db.delete(game)
    gamemodels = db.query(models.GameModel).filter(models.GameModel.username == user.username)
    for gamemodel in gamemodels:
        db.delete(gamemodel)
    db.delete(user)
    db.commit()