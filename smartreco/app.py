import streamlit as st
from streamlit_lottie import st_lottie
import requests
import sqlite3
from utils import get_movie_poster
from reco_engine import Recommender

# Sayfa Ayarları
st.set_page_config(page_title="SmartReco 🎬", layout="wide")

# ---------- LOTTIE ANİMASYON ----------
def load_lottie_url(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

lottie_animation = load_lottie_url("https://assets2.lottiefiles.com/packages/lf20_myejiggj.json")

# ---------- CSS - ARKA PLAN (assets klasöründen) ----------
st.markdown("""
<style>
.stApp {
    background-image: url("assets/ChatGPT Image 7 Ağu 2025 16_12_14.png");
    background-size: cover;
    background-attachment: fixed;
    background-repeat: no-repeat;
    background-position: center;
}
html, body, [class*="css"] {
    color: white;
    font-family: 'Segoe UI', sans-serif;
}
h1, h2, h3 {
    color: white;
}
.stButton>button {
    background-color: #00b894;
    color: white;
    border-radius: 8px;
    padding: 0.5em 1em;
    transition: all 0.2s ease-in-out;
}
.stButton>button:hover {
    background-color: #0984e3;
    transform: scale(1.05);
}
.card:hover {
    transform: scale(1.07);
    transition: 0.3s ease-in-out;
    box-shadow: 0 8px 16px rgba(255,255,255,0.2);
}
.footer {
    text-align: center;
    padding: 1em;
    color: #ccc;
    font-size: 0.8em;
}
</style>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
st.sidebar.image("assets/logo.png", width=200)
st.sidebar.title("🎬 SmartReco Menü")
menu = st.sidebar.radio("Sayfa Seç", ["Film Öneri", "Hakkında", "İletişim"])

# ---------- ANASAYFA ----------
if menu == "Film Öneri":
    with st.container():
        st_lottie(lottie_animation, height=300, key="welcome")

    st.title("🎞️ Akıllı Film Öneri Sistemi")

    conn = sqlite3.connect("database/films.db")
    df = conn.execute("SELECT title FROM films").fetchall()
    conn.close()
    film_list = [row[0] for row in df]

    selected_film = st.selectbox("Bir film seçin 🎥", film_list)

    if st.button("🚀 Önerileri Göster"):
        recommender = Recommender()
        öneriler = recommender.recommend(selected_film, top_n=5)

        if öneriler:
            st.markdown("## 📍 Önerilen Filmler")
            cols = st.columns(5)
            for idx, film in enumerate(öneriler):
                with cols[idx]:
                    st.markdown(f'<div class="card">', unsafe_allow_html=True)
                    poster_url = get_movie_poster(film['title'])
                    if poster_url:
                        st.image(poster_url, width=140)
                    st.write(f"**{film['title']}**")
                    st.markdown("⭐" * int(float(film['rating'])), unsafe_allow_html=True)
                    st.markdown("</div>", unsafe_allow_html=True)

            st.markdown("### 🔍 Detaylı Bilgi")
            detay_film = st.selectbox("Detaylarını görmek istediğin filmi seç:", [f['title'] for f in öneriler])

            conn = sqlite3.connect("database/films.db")
            film_detay = conn.execute(
                "SELECT title, year, genre, rating, description FROM films WHERE title=?",
                (detay_film,)
            ).fetchone()
            conn.close()

            if film_detay:
                title, year, genre, rating, description = film_detay
                st.write(f"**🎬 Başlık:** {title}")
                st.write(f"**📅 Yıl:** {year}")
                st.write(f"**🎭 Tür:** {genre}")
                st.write(f"**⭐ Puan:** {rating}")
                st.write(f"**📝 Açıklama:** {description or 'Açıklama mevcut değil.'}")
        else:
            st.warning("❌ Öneri bulunamadı.")

# ---------- HAKKINDA ----------
elif menu == "Hakkında":
    st.markdown("<h1 style='font-size: 40px;'>ℹ️ SmartReco Nedir?</h1>", unsafe_allow_html=True)
    st.markdown("""
        <p style='font-size: 20px;'>
        <b>SmartReco</b>, yapay zeka ve veri bilimi tekniklerini kullanarak kullanıcılara kişiselleştirilmiş film önerileri sunan modern bir uygulamadır.
        </p>
        <p style='font-size: 20px;'>
        Uygulama, <b>içerik tabanlı (content-based)</b> ve <b>puan tabanlı (rating-based)</b> filtreleme yöntemlerini birleştirerek daha doğru ve etkili sonuçlar üretir.
        </p>
        <h3 style='font-size: 24px;'>🎬 Özellikler:</h3>
        <ul style='font-size: 18px;'>
            <li>📁 SQLite veri tabanı ile hızlı ve hafif veri yönetimi</li>
            <li>🔍 İçerik benzerliğine göre film eşleştirme</li>
            <li>⭐ Kullanıcı puanlarına dayalı öneri motoru</li>
            <li>🎨 Streamlit ile sade, modern ve kullanıcı dostu arayüz</li>
            <li>🧠 NLP teknikleri ile film açıklamalarını analiz etme</li>
        </ul>
        <h3 style='font-size: 24px;'>🚀 Neden SmartReco?</h3>
        <p style='font-size: 18px;'>
        Film seçmek bazen zaman alıcı olabilir. SmartReco, izleme alışkanlıklarınıza ve tercihlerinize uygun seçenekler sunarak zaman kazandırır ve izleme deneyiminizi iyileştirir.
        </p>
        <h3 style='font-size: 24px;'>🔧 Teknolojiler:</h3>
        <ul style='font-size: 18px;'>
            <li>Python</li>
            <li>Pandas, NumPy</li>
            <li>Scikit-learn (Makine öğrenmesi)</li>
            <li>SQLite (Veritabanı)</li>
            <li>Streamlit (Arayüz)</li>
        </ul>
    """, unsafe_allow_html=True)

# ---------- İLETİŞİM ----------
elif menu == "İletişim":
    st.title("📩 İletişim")
    st.markdown("Bu projeyi geliştiren kişi:")
    st.write("**Mustafa Emre Gök**")
    st.markdown("[GitHub](https://github.com/emre3443) | [LinkedIn](https://www.linkedin.com/in/mustafaemregok/)")

# ---------- FOOTER ----------
st.markdown('<div class="footer">© 2025 SmartReco | Film öneri projesi</div>', unsafe_allow_html=True)
