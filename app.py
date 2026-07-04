import pickle

import joblib
import streamlit as st
from streamlit import button

st.title("Movie Recommendation System")

with open("02_natural_lang_processing/02_movie_recommend_streamlit/movies.pickle", "rb") as m:
    movies = pickle.load(m)

similarities = joblib.load("02_natural_lang_processing/02_movie_recommend_streamlit/similarity.joblib")


def recommend(movie_name):
    recommended_movies = []
    movie_index = movies[movies["title"] == movie_name].index[0]
    recommendations = similarities[movie_index]
    ## sort the similarities into descending order to get most similar values, indexing will be 1:6.
    movie_list = sorted(enumerate(recommendations), reverse=True, key=lambda x: x[1])[1:6]
    for i in movie_list:
        idx = i[0]
        recommended_movies.append(movies.iloc[idx]["title"])
    return recommended_movies


movie_names = movies["title"].values

name_movie = st.selectbox("Enter the Movie Name", movie_names)

if button("Recommend"):
    r = recommend(name_movie)
    st.write("The Recommended Movies are:")
    for i in r:
        st.write(i)
