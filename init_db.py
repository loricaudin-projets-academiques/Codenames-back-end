from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import models
import sqlite3
import os

DATABASE_URL = "sqlite:///./sql_app.db"  # URL de la base de données SQLite
DEFAULT_SQL = "default_bdd.sql"  # Fichier SQL contenant les données par défaut

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    # Crée les tables dans la base de données
    models.Base.metadata.create_all(bind=engine)

    # Vérifie si la base de données existe déjà
    if os.path.exists(DATABASE_URL.replace("sqlite:///", "")):
        print("La base de données existe déjà.")
    else:
        print("Base de données créée.")

    # Exécution du script SQL pour insérer des données par défaut
    if os.path.exists(DEFAULT_SQL):
        print(f"Exécution du fichier {DEFAULT_SQL} pour insérer des données par défaut...")
        # Connexion à la base de données SQLite pour exécuter le fichier SQL
        conn = sqlite3.connect(DATABASE_URL.replace("sqlite:///", ""))
        cursor = conn.cursor()

        # Lecture et exécution du fichier SQL
        with open(DEFAULT_SQL, 'r') as sql_file:
            sql_script = sql_file.read()
            cursor.executescript(sql_script)  # Exécuter l'ensemble du script SQL

        # Commit et fermeture de la connexion
        conn.commit()
        conn.close()

    # Vous pouvez ajouter plus de logique si nécessaire ici, par exemple, vérifier si certaines données existent déjà.

if __name__ == "__main__":
    init_db()
