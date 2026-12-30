# 🎬 CineMatch – Movie Recommendation System

**Discover movies you'll love!**

CineMatch is a content-based movie recommendation system built using Python and Machine Learning. It recommends movies based on similarities in genres, keywords, cast, crew and movie descriptions.

## ✨ Features

- Search and select movies.
- Get 5 similar movie recommendations.
- Content-based filtering.
- Interactive Streamlit web application.
- Movie poster integration using TMDB API.
- Brown and beige themed user interface.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity
- Streamlit
- TMDB API

## 🧠 How It Works

1. Load and clean the TMDB movie dataset.
2. Extract movie genres, keywords, cast, director and overview.
3. Combine these features into movie tags.
4. Apply TF-IDF Vectorization.
5. Calculate movie similarities using Cosine Similarity.
6. Recommend the five most similar movies.

## 📂 Project Structure

```text
Movie_Recommendation_System/
├── data/
├── models/
│   ├── movies.pkl
│   └── similarity_compressed.pkl
├── .streamlit/
├── app.py
├── main.py
├── movie_recommendation.ipynb
├── .gitignore
└── README.md
```

## 🚀 How to Run

1. Clone this repository:

```bash
git clone https://github.com/sameera2102/CineMatch-Movie-Recommendation.git
```

2. Navigate to the project folder:

```bash
cd CineMatch-Movie-Recommendation
```

3. Install the required libraries:

```bash
pip install pandas numpy scikit-learn streamlit requests joblib
```

4. Configure your TMDB API token in `.streamlit/secrets.toml`:

```toml
TMDB_API_TOKEN = "your_tmdb_read_access_token"
```

5. Start the application:

```bash
python -m streamlit run app.py
```

## 📊 Dataset

TMDB 5000 Movie Metadata Dataset from Kaggle.

## 🎯 Project Goal

This project was created as a hands-on learning experience to understand content-based recommendation systems and practical machine learning.

---

**Built with Python and a love for movies! 🍿**
