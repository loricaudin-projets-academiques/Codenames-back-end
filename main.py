from datetime import timedelta
import datetime
from typing import List
from sqlite3 import Date
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

import crud, models, schemas, auth
from database import engine
from get_db import get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

database = r"sql_app.db"

@app.get("/users/me", response_model=schemas.User)
def read_users_me(
    current_user: schemas.User = Depends(auth.get_current_user)
):
    return current_user

@app.post("/token", response_model=schemas.Token)
def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = auth.authenticate_user(db=db, username=form_data.username, password=form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Mauvais mot de passe ou nom d'utilisateur",
            headers={"WWW-Authenticate": "Bearer"}
        )
    access_token_expires = timedelta(minutes=int(auth.ACCESS_TOKEN_EXPIRE_MINUTES))
    access_token = auth.create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

@app.post("/register/", response_model=schemas.UserResponse)
def create_user(
    user: schemas.UserPersonalInfo,
    db: Session = Depends(get_db)
):
    try:
        return auth.create_user(db=db, user=user)
    except:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Le nom d'utilisateur est déjà pris",
            headers={"WWW-Authenticate": "Bearer"}
        )

@app.get("/card/{gameModel}/{word}", response_model=schemas.Card)
def get_card(gameModel: int, word: str, db: Session = Depends(get_db)):
    return crud.get_card(db=db, gameModel=gameModel, word=word)

@app.get("/association/{gameModel}/{key_word}")
def get_association(gameModel, key_word):
    return crud.get_association(gameModel=gameModel, key_word=key_word)

@app.post("/association", response_model=schemas.AssociationInDB)
def create_association(
    association: schemas.Association,
    cards: list[schemas.CardInDb],
    db: Session = Depends(get_db)
):
    created_association = crud.create_association(db=db, association=association)
    for card in cards:
        crud.set_association_card(db=db, gameModel=association.id_gamemodel, word=card.word, id_association=created_association.id_association)
    return created_association

@app.delete("/association")
def delete_association(
    id_association: int,
    db: Session = Depends(get_db)
):
    try:
        crud.reset_cards_association(db=db, id_association=id_association)
        crud.delete_association(db=db, id_association=id_association)
    except:
        raise HTTPException(
           status_code=status.HTTP_404_NOT_FOUND,
           detail="L'association n'existe pas"
       )

@app.get("/{idgameModel}/associations", response_model=list[schemas.AssociationWithCount])
def get_game_model_associations(
    idgameModel:int,
    db: Session = Depends(get_db)
):
    try:
        return crud.get_associations_game_model(id_gameModel=idgameModel, db=db)
    except:
       raise HTTPException(
           status_code=status.HTTP_404_NOT_FOUND,
           detail="Le gamemodel n'existe pas"
       )
    
@app.get("/{idgameModel}/resume_associations", response_model=list[schemas.AssociationWithCards])
def get_game_model_associations(
    idgameModel:int,
    db: Session = Depends(get_db)
):
    try:
        return crud.get_associations_game_model(id_gameModel=idgameModel, db=db, showCards=True)
    except:
       raise HTTPException(
           status_code=status.HTTP_404_NOT_FOUND,
           detail="Le gamemodel n'existe pas"
       )

@app.get("/new_model", response_model=schemas.GameModelWithCardsVisible)
def create_gamemodel(
    current_user: schemas.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    return crud.create_gamemodel(db=db, username=current_user.username)

@app.put("/finished_gamemodel")
def finished_game_model(id_gamemodel: int, title: str, db:Session = Depends(get_db)):
    return crud.update_title_game_model(db=db, id_gamemodel=id_gamemodel, title=title)

@app.delete("/gamemodel")
def delete_gamemodel(
    id_gamemodel: int,
    current_user: schemas.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    try:
        gamemodel = crud.get_gamemodel(db, id_gamemodel)
    except:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Le gamemodel n'existe pas"
        )
    if(gamemodel.username != current_user.username):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous ne pouvez supprimer que vos propres parties"
        )
    crud.delete_cards_by_gamemodel(db, id_gamemodel)
    crud.delete_associations_by_gamemodel(db, id_gamemodel)
    crud.delete_gamemodel(db, id_gamemodel)
    
@app.get("/gamemodel", response_model=schemas.GameModelWithCards)
def get_gamemodel(
    id_gamemodel: int,
    db: Session = Depends(get_db)
):
    try:
        return crud.get_gamemodel_cards(db=db, id_gamemodel=id_gamemodel)
    except:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Le gamemodel n'existe pas"
        )

@app.post("/game", response_model=schemas.Game)
def create_played_game(
    id_gamemodel: int,
    rounds: int,
    won: bool,
    current_user: schemas.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    game = schemas.Game(
        username= current_user.username,
        id_gamemodel= id_gamemodel,
        nb_rounds= rounds,
        won= won
    )
    return crud.create_game(db=db, game=game)

@app.get("/statistics")
def get_statistics(
    user: schemas.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    nbGames = crud.get_nb_game_by_username(db=db, user=user)
    percentageSuccess = crud.get_percentage_success_by_username(db=db, user=user)
    avgNbRounds = crud.get_avg_nb_rounds_by_username(db=db, user=user)
    score = crud.get_nb_score_by_username(db=db, user=user)

    statistics = {
        "nbGames": nbGames,
        "score": score,
        "percentageSuccess": percentageSuccess,
        "avgNbRounds": avgNbRounds
    }
    return statistics

@app.get("/history", response_model=List[schemas.History])
def get_history(
    current_user: schemas.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    return crud.get_history_by_user(db=db, username=current_user.username)

@app.post("/history", response_model=schemas.History)
def create_history(
    id_game: int,
    id_gamemodel: int,
    nb_rounds: int,
    won: bool,
    score: int,
    cards: list[schemas.CardDisplayed],
    associations: list[schemas.AssociationWithCards],
    current_user: schemas.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    history = schemas.History(
        username= current_user.username,
        date= datetime.date.today(),
        id_game= id_game,
        id_gamemodel= id_gamemodel,
        nb_rounds= nb_rounds,
        won= won,
        score= score,
        cards= cards,
        associations= associations
    )
    return crud.create_history(db=db, history=history)


@app.get("/games", response_model=List[schemas.GameModel])
def get_games(
        db: Session = Depends(get_db)
):
    return crud.get_all_games(db=db)

@app.delete("/user/me")
def delete_user(
    current_user: schemas.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    crud.delete_user(db=db, user=current_user)