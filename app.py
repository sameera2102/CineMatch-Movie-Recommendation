
import streamlit as st
import pandas as pd
import pickle
import joblib
import requests

# =====================================
# 1. PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="CineMatch",
    page_icon="🎬",
    layout="wide"
)

# =====================================
# 2. CUSTOM DESIGN
# =====================================

st.markdown("""
<style>

.stApp {
    background-color: #281810;
    color: #E8D9C5;
}

h1, h2, h3, p, label {
    color: #E8D9C5 !important;
}

.movie-title {
    color: #E8D9C5;
    font-size: 42px;
    font-weight: bold;
    text-align: center;
}

.subtitle {
    color: #B99A78;
    text-align: center;
    font-size: 18px;
}

div.stButton > button {
    background-color: #526B43;
    color: white;
    border-radius: 10px;
    border: none;
    font-weight: bold;
    height: 45px;
}

div.stButton > button:hover {
    background-color: #6F875C;
    color: white;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #42291D;
    border: 1px solid #B99A78;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)

# =====================================
# 3. LOAD SAVED ML MODEL
# =====================================
@st.cache_resource
def load_data():

    with open("models/movies.pkl", "rb") as f:
        movies = pickle.load(f)

    similarity = joblib.load("models/similarity_compressed.pkl")

    movies = movies.reset_index(drop=True)

    if "release_year" not in movies.columns:
        movies["release_year"] = pd.to_datetime(
            movies["release_date"],
            errors="coerce"
        ).dt.year

    return movies, similarity


movies, similarity = load_data()


# =====================================
# 4. FETCH MOVIE POSTER
# =====================================

@st.cache_data(ttl=86400, show_spinner=False)
def fetch_movie_poster(movie_id):

    try:

        token = st.secrets["TMDB_API_TOKEN"]

        url = f"https://api.tmdb.org/3/movie/{int(movie_id)}"

        headers = {
            "Authorization": f"Bearer {token}",
            "accept": "application/json"
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=2
        )

        if response.status_code == 200:

            data = response.json()
            poster_path = data.get("poster_path")

            if poster_path:
                return (
                    "https://image.tmdb.org/t/p/w500"
                    + poster_path
                )

    except Exception:
        return None

    return None


# =====================================
# 5. RECOMMENDATION FUNCTION
# =====================================

def recommend(movie_name, selected_year=None):

    selected_movie = movies[
        movies["title"].astype(str).str.strip().str.lower()
        == movie_name.strip().lower()
    ]

    if selected_year is not None:
        selected_movie = selected_movie[
            selected_movie["release_year"] == selected_year
        ]

    if selected_movie.empty:
        st.error("Movie not found in our dataset.")
        return

    if len(selected_movie) > 1:
        st.warning("Please select a release year.")
        return

    movie_index = selected_movie.index[0]

    distances = similarity[movie_index]

    recommended_indices = distances.argsort()[::-1][1:6]

    st.markdown("## ✨ Your Recommendations")

    columns = st.columns(5)

    for number, index in enumerate(recommended_indices):

        movie_title = str(movies.iloc[index]["title"])
        movie_id = movies.iloc[index]["id"]

        with columns[number]:

            with st.container(border=True):

                st.caption(f"RECOMMENDATION #{number + 1}")

                poster_url = fetch_movie_poster(movie_id)

                if poster_url:
                    st.image(
                        poster_url,
                        use_container_width=True
                    )
                else:
                    st.markdown(
                        "🎬",
                        text_alignment="center"
                    )
                    st.caption("Poster currently unavailable")

                st.markdown(f"**{movie_title}**")


# =====================================
# 6. APP HEADER
# =====================================

st.markdown(
    '<div class="movie-title">🎬 CineMatch</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Your Personal Movie Recommendation System'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# =====================================
# 7. MOVIE SELECTION
# =====================================

st.subheader("🍿 Find Your Next Favourite Movie")

movie_list = sorted(
    movies["title"].dropna().astype(str).unique().tolist()
)

selected_movie = st.selectbox(
    "Choose a movie",
    movie_list
)

matching_movies = movies[
    movies["title"].astype(str) == selected_movie
]

years = matching_movies["release_year"].dropna().unique()

selected_year = None

if len(years) > 1:

    selected_year = st.selectbox(
        "Choose release year",
        sorted([int(y) for y in years])
    )

# =====================================
# 8. RECOMMENDATION BUTTON
# =====================================

if st.button("✨ Recommend Movies", use_container_width=True):

    recommend(selected_movie, selected_year)

# =====================================
# 9. FOOTER
# =====================================

st.divider()

st.caption(
    "Made with ❤️ using Python, Machine Learning and Streamlit"
)

st.caption(
    "CineMatch | Your Personal Movie Recommendation System"
)
