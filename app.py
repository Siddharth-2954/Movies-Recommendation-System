import streamlit as st
import nltk
import sklearn
import pandas as pd
import pickle
import joblib

st.title("Movie Recommendation System")

with open("movies.pickle", "rb") as m:
    movies = pickle.load(m)

similarity = joblib.load("similarity.joblib")

movies_names = movies['title'].values


def recommend(name_movies):
    movie_index = movies[movies['title']==name_movies].index[0]
    recommendations = similarity[movie_index]
    movie_list = sorted(enumerate(recommendations), reverse=True, key=lambda x: x[1])[1:6]
    recommended_movies = []
    for i in movie_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies

name_movies = st.selectbox("Enter the movie name", movies_names)

if st.button("Recommend"):
    r = recommend(name_movies)

    st.write("The Recommended movies are: ")

    for i in r: 
        st.write(i)