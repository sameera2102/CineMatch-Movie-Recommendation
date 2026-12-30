
import pickle
import pandas as pd

# 1. LOAD SAVED DATA

with open("models/movies.pkl", "rb") as file:
    movies = pickle.load(file)

with open("models/similarity.pkl", "rb") as file:
    similarity = pickle.load(file)

print("Movie dataset loaded successfully!")
print("Similarity matrix loaded successfully!")

print("Movies shape:", movies.shape)
print("Similarity shape:", similarity.shape)


# 2. CREATE RELEASE YEAR

movies["release_year"] = pd.to_datetime(
    movies["release_date"],
    errors="coerce"
).dt.year


# 3. RECOMMENDATION FUNCTION

def recommend(movie, year=None):

    selected_movie = movies[
        movies["title"].str.lower() == movie.strip().lower()
    ]

    if year is not None:
        selected_movie = selected_movie[
            selected_movie["release_year"] == year
        ]

    if selected_movie.empty:
        print("Movie not found in our dataset!")
        return

    if len(selected_movie) > 1:
        print("Multiple movies found!")
        print("Please enter the release year.")
        return

    movie_index = selected_movie.index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )

    print(f"\nRecommendations for {movie}:\n")

    for i in movies_list[1:6]:
        print("🎬", movies.iloc[i[0]]["title"])


# 4. TAKE USER INPUT

movie = input("Enter a movie name: ")

year_input = input(
    "Enter release year (press Enter if not needed): "
)

if year_input.strip():
    recommend(movie, int(year_input))
else:
    recommend(movie)
