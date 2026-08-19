

import requests

response = requests.get(
    "https://jsonplaceholder.typicode.com/users",
    timeout=10
)
data = response.json()
import pandas as pd

df = pd.DataFrame(data)

print(df.isna().sum())
df = df[["id", "name", "email", "phone"]]
print(df.duplicated().sum())
df["name"] = df["name"].str.strip().str.lower()
df["email"] = df["email"].str.strip().str.lower()
df.to_csv("data/cleaned_users.csv", index=False)
from sqlalchemy import create_engine

from sqlalchemy import create_engine
from sqlalchemy.engine import URL

connection_url = URL.create(
    "postgresql+psycopg2",
    username="postgres",
    password="123456",
    host="localhost",
    port=5433,
    database="training_db"
)

engine = create_engine(connection_url)

try:
    with engine.connect() as connection:
        print("Connexion PostgreSQL réussie !")
except Exception as e:
    print("Erreur :", repr(e))
print("Données chargées avec succès !")
df.to_sql(
    "users",
    engine,
    if_exists="replace",
    index=False
)

print("Données chargées avec succès !")