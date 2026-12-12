import streamlit as st
import pickle
import pandas as pd
import requests
from pathlib import Path

def fetch_poster(movie_id):
    try:
        api_key = st.secrets["TMDB_API_KEY"]

        response = requests.get(
            f"https://api.themoviedb.org/3/movie/{movie_id}",
            params={
                "api_key": api_key,
                "language": "en-US"
            },
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        poster_path = data.get("poster_path")

        if poster_path:
            return "https://image.tmdb.org/t/p/w500/" + poster_path

        return None

    except (requests.RequestException, KeyError, ValueError):
        return None


def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted( list( enumerate(distances)), reverse = True, key = lambda x:x[1] )[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id

        recommended_movies.append(movies.iloc[i[0]].title)

        # fetch the movie poster from api
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_posters



BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / "movies_dict.pkl", "rb") as file:
    movies_dict = pickle.load(file)

movies = pd.DataFrame(movies_dict)

with open(BASE_DIR / "similarity.pkl", "rb") as file:
    similarity = pickle.load(file)


st.title("Movies Recommender System")

st.write("Welcome to my Movie Recommender System!")

selected_movie_name = st.selectbox(
    'How would you like to get movie recommendations?',
    movies['title'].values
)

if st.button('Show Recommendations'):
    
    names, posters = recommend(selected_movie_name)

    col1, col2, col3, col4, col5 = st.columns(5)

    for i in range(len(names)):
        with [col1, col2, col3, col4, col5][i]:
            st.text(names[i])

            if posters[i] is not None:
                st.image(posters[i])
            else:
                st.write("Poster not available")
