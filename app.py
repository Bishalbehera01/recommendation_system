import streamlit as st
import requests
import re
import pandas as pd
import base64

from data_loader import load_data
from collaborative import popularity_score

OMDB_API_KEY = "5df2a738"

# ------------------ VIDEO BACKGROUND -------------------m 

def get_base64(file):
    with open(file, "rb") as f:
        return base64.b64encode(f.read()).decode()

movie_bg = get_base64("movie.mp4")
laptop_bg = get_base64("laptop.mp4")

def set_bg(video_base64):
    st.markdown(f"""
    <style>
    .video-bg {{
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        object-fit: cover;
        z-index: -1;
        opacity: 0.25;
    }}
    </style>

    <video autoplay loop muted class="video-bg">
        <source src="data:video/mp4;base64,{video_base64}" type="video/mp4">
    </video>
    """, unsafe_allow_html=True)

# ------------------ STYLE ------------------

st.markdown("""
<style>
.card {
    padding: 12px;
    border-radius: 15px;
    background-color: rgba(28,31,38,0.85);
    text-align: center;
    box-shadow: 0 4px 12px rgba(0,0,0,0.5);
    transition: transform 0.2s;
}

.card:hover {
    transform: scale(1.05);
}

.title {
    font-size: 16px;
    font-weight: bold;
    margin-top: 8px;
    color: white;
}

.price {
    color:white;
    font-size: 18px;
    font-family: 'Times New Roman';
}

.rating {
    color: #ffd700;
}
</style>
""", unsafe_allow_html=True)

# ------------------ HELPERS ------------------

def clean_title(title):
    return re.sub(r"\(\d{4}\)", "", title).strip()

@st.cache_data
def get_poster(title):
    title = clean_title(title)
    url = f"http://www.omdbapi.com/?t={title}&apikey={OMDB_API_KEY}"
    try:
        data = requests.get(url).json()
        if data.get("Response") == "True":
            return data.get("Poster", "")
        return "https://via.placeholder.com/200x300?text=No+Image"
    except:
        return "https://via.placeholder.com/200x300?text=Error"

@st.cache_resource
def load_all():
    df = load_data()
    return popularity_score(df)

@st.cache_data
def load_laptops():
    df = pd.read_csv("laptop.csv")

    if "Price (Euro)" in df.columns:
        df["Price (Euro)"] = (
            df["Price (Euro)"]
            .astype(str)
            .str.replace(",", "", regex=False)
        )
        df["Price (Euro)"] = pd.to_numeric(df["Price (Euro)"], errors="coerce")

    return df

@st.cache_data
def get_laptop_image(name):
    query = name.replace(" ", "20")
    return f"https://th.bing.com/th?q={query}+laptop&w=400&h=300&c=7&rs=1&p=0"

# ------------------ TABS ------------------

tab1, tab2 = st.tabs(["🎬 Movies", "💻 Laptops"])

# ------------------ MOVIES ------------------

with tab1:
    set_bg(movie_bg)

    st.markdown("<h1 style='text-align:center;color:white;'>🎬 Movie Recommender</h1>", unsafe_allow_html=True)

    df = load_all()

    genres = sorted(set(
        g.strip()
        for genres in df['genres']
        for g in str(genres).split(',')
    ))

    selected = st.multiselect("Select Genres", genres)

    if st.button("🔍 Show Movie Recommendations", key="movie_btn"):

        filtered = df[df['genres'].apply(lambda x: any(g in str(x) for g in selected))]
        filtered = filtered[filtered['vote_average'] >= 6]
        filtered = filtered.sort_values(by=['pop_score','vote_average'], ascending=False)

        cols = st.columns(5)

        for i, (_, row) in enumerate(filtered.head(10).iterrows()):
            with cols[i % 5]:
                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.image(get_poster(row['title']), width="stretch")
                st.markdown(f"<div class='title'>{row['title']}</div>", unsafe_allow_html=True)
                st.markdown(f"<div class='rating'>⭐ {round(row['vote_average'],2)}</div>", unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)

# ------------------ LAPTOPS ------------------

with tab2:
    set_bg(laptop_bg)

    st.markdown("<h1 style='text-align:center;color:white;'>💻 Laptop Recommender</h1>", unsafe_allow_html=True)

    df = load_laptops()

    companies = sorted(df['Company'].dropna().unique())
    selected_company = st.selectbox("Select Brand", companies)

    if st.button("🔍 Show Laptop Recommendations", key="laptop_btn"):

        filtered = df[df['Company'] == selected_company]

        if "rating" in filtered.columns:
            filtered = filtered.sort_values(by="rating", ascending=False)

        cols = st.columns(5)

        for i, (_, row) in enumerate(filtered.head(10).iterrows()):
            with cols[i % 5]:

                title = f"{row['Company']} {row['Product']}"

                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.image(get_laptop_image(title), width="stretch")
                st.markdown(f"<div class='title'>{title}</div>", unsafe_allow_html=True)

                if "rating" in row and pd.notna(row["rating"]):
                    st.markdown(f"<div class='rating'>⭐ {row['rating']}</div>", unsafe_allow_html=True)

                price = row.get("Price (Euro)")

                if pd.notna(price):
                    inr = int(price * 90)
                    st.markdown(f"<div class='price'>₹{inr:,}</div>", unsafe_allow_html=True)
                else:
                    st.caption("Price not available")

                st.markdown('</div>', unsafe_allow_html=True)