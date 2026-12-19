import streamlit as st
import pickle

movies = pickle.load(open('movies.pkl', 'rb'))
similarity=pickle.load(open('sim.pkl','rb'))

movie_list = movies['title'].values

selected_movie = st.selectbox(
    "Select a movie",
    movie_list
)

def recommend(movie):
    movie_index=movies[movies['title']==movie].index[0]
    distances=similarity[movie_index]
    movies_list=sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]
    recommended_movies=[]
    
    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies

if st.button("Recommend"):
    recommendation=recommend(selected_movie)
    for i in recommendation:
        st.write(i)