from datetime import timedelta
from typing import List
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from . import crud, models, schemas, auth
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

# @app.get("new_model", response_model=schemas.GameModel)
# def create_gamemodel(
#     current_user: schemas.User = Depends(auth.get_current_user),
#     db: Session = Depends(get_db)
# ):
#     return crud.create_user(db=db, user=user)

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

@app.get("/new_model", response_model=schemas.GameModelWithCardsVisible)
def create_gamemodel(
    title: str,
    current_user: schemas.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    return crud.create_gamemodel(db=db, username=current_user.username, title=title)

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
    