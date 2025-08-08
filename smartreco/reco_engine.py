import sqlite3
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class Recommender:
    def __init__(self, db_path="database/films.db"):
        self.conn = sqlite3.connect(db_path)
        self.df = pd.read_sql_query("SELECT * FROM films", self.conn)
        self.conn.close()
        self.tfidf_matrix = None
        self.similarity_matrix = None
        self._prepare()

    def _prepare(self):
        # TF-IDF vektörleştirme - description sütunu
        tfidf = TfidfVectorizer(stop_words="english")
        self.tfidf_matrix = tfidf.fit_transform(self.df["description"])

        # Benzerlik matrisini hesapla
        self.similarity_matrix = cosine_similarity(self.tfidf_matrix, self.tfidf_matrix)

    def recommend(self, title, top_n=5):
        if title not in self.df["title"].values:
            return []

        idx = self.df.index[self.df["title"] == title][0]
        sim_scores = list(enumerate(self.similarity_matrix[idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        sim_scores = sim_scores[1:top_n+1]

        recommended_indices = [i[0] for i in sim_scores]
        return self.df.iloc[recommended_indices][["title", "genre", "year", "rating"]].to_dict(orient="records")
