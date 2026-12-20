import streamlit as st
import pickle
import requests
import os
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("api_key")


st.header('Movie Recommender System')

movies = pickle.load(open('movies.pkl', 'rb'))
top_movies=pickle.load(open('sim.pkl','rb'))

movie_list = movies['title'].values

selected_movie = st.selectbox(
    "Select a movie",
    movie_list
)

def fetch_poster(movie_id):
     url = f"https://api.themoviedb.org/3/movie/{movie_id}"

     response = requests.get(url, params={"api_key": API_KEY})

     data = response.json()
     poster_path = data['poster_path']
     full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
     return full_path  

def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    movie_indices = top_movies[movie_index]

    recommended_movies = []
    recommended_movie_posters = []

    for i in movie_indices:

        movie_id = movies.iloc[i].movie_id

        recommended_movie_posters.append(fetch_poster(movie_id))

        recommended_movies.append(movies.iloc[i].title)

    return recommended_movies, recommended_movie_posters


if st.button('Show Recommendation'):
    recommended_movie_names,recommended_movie_posters = recommend(selected_movie)
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(recommended_movie_names[0])
        st.image(recommended_movie_posters[0])
    with col2:
        st.text(recommended_movie_names[1])
        st.image(recommended_movie_posters[1])

    with col3:
        st.text(recommended_movie_names[2])
        st.image(recommended_movie_posters[2])
    with col4:
        st.text(recommended_movie_names[3])
        st.image(recommended_movie_posters[3])
    with col5:
        st.text(recommended_movie_names[4])
        st.image(recommended_movie_posters[4])
