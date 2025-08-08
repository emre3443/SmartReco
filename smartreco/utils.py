import os
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

TMDB_API_KEY = os.getenv("TMDB_API_KEY")

def get_movie_poster(title):
    url = "https://api.themoviedb.org/3/search/movie"
    params = {
        "api_key": TMDB_API_KEY,
        "query": title,
        "language": "tr-TR"
    }
    res = requests.get(url, params=params)
    if res.status_code == 200:
        data = res.json()
        if data["results"]:
            poster_path = data["results"][0].get("poster_path", None)
            if poster_path:
                full_url = "https://image.tmdb.org/t/p/w500" + poster_path
                return full_url
    return None

def load_data(path='data/films.csv'):
    try:
        df = pd.read_csv(path)
        return df
    except FileNotFoundError:
        print(f"{path} not found.")
        return pd.DataFrame()