from fastapi import Depends, FastAPI, HTTPException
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

@app.get("/card/{groupModel}/{idCard}")
def get_card(gameModel, idCard, db: Session = Depends(get_db)):
    return crud.get_card(db=db, gameModel=gameModel, idCard=idCard)

@app.get("/association/{groupModel}/{key_word}")
def get_association(gameModel, key_word):
    return crud.get_association(gameModel=gameModel, key_word=key_word)

@app.post("/")
def create_association(association: schemas.Association, listcard, db: Session = Depends(get_db)):
    crud.create_association(db=db, association=association)
    id_association = crud.get_association(gameModel=association.id_gamemodel, key_word=association.key_word).id_association
    for i in range(len(listcard)):
        crud.set_association_card(db=db, gameModel=association.id_gamemodel, idCard=listcard[i], id_association=id_association)

@app.get("/{idgameModel}/associations")
def get_game_model_associations(idgameModel:int, db: Session = Depends(get_db)):
    crud.get_associations_game_model(id_gameModel=idgameModel, db=db)
