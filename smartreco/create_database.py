import sqlite3
import pandas as pd

def create_database():
    conn = sqlite3.connect("database/films.db")
    cur = conn.cursor()

    # Var olan tabloyu sil (dikkat, veri kaybı olur)
    cur.execute("DROP TABLE IF EXISTS films")

    # Yeni tablo oluştur, description sütunu eklendi
    cur.execute("""
    CREATE TABLE films (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        year INTEGER,
        genre TEXT,
        rating REAL,
        description TEXT
    )
    """)

    # films.csv dosyasını oku
    df = pd.read_csv("data/films.csv")

    # Her satırı tabloya ekle
    for _, row in df.iterrows():
        cur.execute("""
        INSERT INTO films (title, year, genre, rating, description)
        VALUES (?, ?, ?, ?, ?)
        """, (
            row["title"],
            int(row["year"]) if not pd.isna(row["year"]) else None,
            row["genre"],
            float(row["rating"]) if not pd.isna(row["rating"]) else None,
            row.get("description", None)
        ))

    conn.commit()
    conn.close()
    print("Veritabanı başarıyla oluşturuldu ve veri eklendi.")

if __name__ == "__main__":
    create_database()