from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import models
import sqlite3
import os

DATABASE_URL = "sqlite:///./sql_app.db"
DEFAULT_SQL = "default_bdd.sql"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    models.Base.metadata.create_all(bind=engine)
    
    if os.path.exists(DEFAULT_SQL):
        conn = sqlite3.connect(DATABASE_URL.replace("sqlite:///", ""))
        cursor = conn.cursor()

        with open(DEFAULT_SQL, 'r') as sql_file:
            sql_script = sql_file.read()
            cursor.executescript(sql_script)

        conn.commit()
        conn.close()

if __name__ == "__main__":
    init_db()
