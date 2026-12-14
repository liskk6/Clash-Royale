import json
import os

import requests
from urllib.parse import  quote
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("CR_API_KEY")
PLAYER_TAG = quote(os.getenv("PLAYER_TAG"))

if not API_KEY:
    raise ValueError("There is no API KEY")


header = {"Authorization" : f"Bearer {API_KEY}"}
cards = requests.get("https://api.clashroyale.com/v1/cards", headers=header).json()

with open("cards.json", "w") as file:
    json.dump(cards, file)

print(cards)