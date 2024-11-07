import random
from typing import List

from sqlalchemy import Null
from . import schemas, models
from sqlalchemy.orm import Session
from . import get_db
from passlib.hash import sha256_crypt
from datetime import datetime, timedelta
from fastapi import FastAPI, HTTPException

def create_user(db:Session, user:schemas.User):
    hashed_password = sha256_crypt.hash(user.password)
    db_user = models.User(
        username = user.username,
        hashed_password = hashed_password
    )
    try:
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    except:
        raise HTTPException(status_code=400, detail="Username already exist")
    
def create_gamemodel(db:Session, username):
    db_gamemodel = models.GameModel(
        id_user = username,
        creation_date = datetime.today().date()
    )
    try:
        db.add(db_gamemodel)
        db.commit()
        db.refresh(db_gamemodel)
        return db_gamemodel
    except:
        raise HTTPException(status_code=400, detail="Username already exist")


def create_card(db: Session, card: schemas.Card) :
    db_card = models.Card(
        word = card.word,
        type = card.type,
        gamemodel = card.gamemodel,
        id_association = card.id_association
    )
    db.add(db_card)
    db.commit()
    db.refresh(db_card)
    return db_card

def create_game(db: Session, game:schemas.Game) :
    db_game = models.Game(
        username = game.id_user,
        id_gamemodel = game.id_gamemodel,
        nb_rouds = game.nb_rounds,
        date = datetime.today().date()
    )
    db.add(db_game)
    db.commit()
    db.refresh(db_game)
    return db_game

def create_association(db: Session, association: schemas.Association):
    db_association = models.Association(
        id_gamemodel = association.id_gamemodel,
        key_word = association.key_word,
    )
    try:
        get_game_model(db=db ,id_gameModel=association.id_gamemodel)
    except:
        raise HTTPException(status_code=404, detail="GameMedel not found")
    
    db.add(db_association)
    db.commit()
    db.refresh(db_association)
    return db_association

def get_association_by_id(db:Session, id_association:int):
    return db.query(models.Association).filter(models.Association.id_association == id_association).first()

def get_association(db:Session, gameModel:int, key_word: str):
    return db.query(models.Association).filter(db.and_(models.Association.id_gamemodel == gameModel,  models.Association.key_word == key_word)).first()

def get_user_by_id(db:Session, username:str):
    return db.query(models.User).filter(models.User.username == username).first()

def get_card(db: Session, gameModel, idCard):
    return db.query(models.Card).filter(db.and_(models.Card.gamemodel == gameModel, models.Card.id_card == idCard)).first()

def get_game_model(db: Session, id_gameModel):
    try :
        return db.query(models.GameModel).filter(models.GameModel.id_gamemodel == id_gameModel).first()
    except : 
        raise ValueError()
    
def get_associations_game_model(db: Session, id_gameModel):
    try:
        return db.query(models.Association.id_association).filter(models.Association.id_gamemodel == id_gameModel).all()
    except:
        return ValueError()
    
def set_association_card(db: Session, idCard, gameModel, id_association):
    return db.query(models.Card).filter(db.and_(models.Card.gamemodel == gameModel, models.Card.id_card == idCard)).\
        update({"id_association": id_association}, synchronize_session='evaluate')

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
    gameModel = models.GameModel(
        username = username,
        creation_date = datetime.now()
    )
    db.add(gameModel)
    db.commit()
    words = get_words(db)
    cards = create_cards_from_words(db, words, gameModel.id_gamemodel)
    gameModelWithCards = schemas.GameModelWithCards(
        id_gamemodel=gameModel.id_gamemodel,
        username=gameModel.username,
        creation_date=gameModel.creation_date,
        cards=cards
    )
    return gameModelWithCards

def get_words(db: Session):
    words = db.query(models.Word.word).all()
    random.shuffle(words)
    selected_words = words[0:25]
    return selected_words

def create_cards_from_words(db: Session, words: List[schemas.Word], gamemodelId: int):
    cards = []
    agentsRemaining = 7
    assassingAssigned = False
    for word in words:
        if not assassingAssigned:
            type = "ASSASSINGCARD"
            assassingAssigned = True
        elif agentsRemaining > 0:
            type = "AGENTCARD"
            agentsRemaining -= 1
        else:
            type = "KEYCARD"
        card = models.Card(
            word = word.word,
            type = type,
            gamemodel = gamemodelId
        )
        db.add(card)
        db.commit()
        cards.append(schemas.Card(
            id_card=card.id_card,
            word=card.word,
            type=card.type,
            gamemodel=card.gamemodel,
            id_association=card.id_association
        ))
    return cards