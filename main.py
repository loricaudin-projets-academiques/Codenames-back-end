from sqlite3 import Date
from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from . import crud, models, schemas
from .database import engine
from .get_db import get_db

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

@app.post("/register/", response_model=schemas.UserResponse)
def create_user(
    user: schemas.User,
    db: Session = Depends(get_db)
):
    return crud.create_user(db=db, user=user)

@app.get("/statistics")
def get_history(
    user: str,
    db: Session = Depends(get_db)
):
    nbGames = crud.get_nb_game_by_username(db=db, username=user)
    percentageSuccess = crud.get_percentage_success_by_username(db=db, username=user)
    avgNbRounds = crud.get_avg_nb_rounds_by_username(db=db, username=user)

    statistics = {
        "username": user,
        "nbGames": nbGames,
        "percentageSuccess": percentageSuccess,
        "avgNbRounds": avgNbRounds
    }
    return statistics

@app.get("/history")
def get_history(
    db: Session = Depends(get_db)
):
    history = db.query(models.Game).all()
    history.reverse()
    return history

@app.post("/history/add", response_model=schemas.Game)
def add_history(
    game: schemas.Game,
    db: Session = Depends(get_db)
):
    new_stat = models.Game(
        id_game = game.id_game,
        id_gamemodel = game.id_gamemodel,
        username = game.username,
        nb_rounds = game.nb_rounds,
        date = Date(2024, 11, 3),
        won = game.won
    )
    
    db.add(new_stat)
    db.commit()
    db.refresh(new_stat)
    return new_stat