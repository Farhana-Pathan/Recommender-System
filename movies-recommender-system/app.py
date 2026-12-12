import streamlit as st
import pickle
import pandas as pd
import requests

def fetch_poster(movie_id):
    response = requests.get('https://api.themoviedb.org/3/movie/{}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US'.format(movie_id))

    data = response.json()

    return "https://image.tmdb.org/t/p/w500/" + data['poster_path']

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


movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)
# movies_list = movies_list['title'].values

similarity = pickle.load(open('similarity.pkl', 'rb'))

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
