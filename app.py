import streamlit as st
import pandas as pd
import pickle
import requests
import time

movies_dict= pickle.load(open('movie_dict.pkl','rb' ))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl','rb' ))

def fetch_poster(movie_id):
    url = f'https://api.themoviedb.org/3/movie/{movie_id}?api_key=99b3bfa19074daaaea2b9e5c3d63f5b5&language=en-US'
    for attempt in range(3):  # try up to 3 times
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            poster_path = data.get('poster_path')
            if poster_path:
                return 'https://image.tmdb.org/t/p/w500' + poster_path
            else:
                return "https://via.placeholder.com/500x750?text=No+Image"
        except requests.exceptions.RequestException as e:
            if attempt < 5:  # retry only for first 2 failures
                time.sleep(.1)  # wait before retrying
                continue
            else:
                st.error(f"Error fetching poster: {e}")
                return "https://via.placeholder.com/500x750?text=Error"

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_movie_poster = []

    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        # fetch poster of the movie using API through movie_id
        recommended_movie_poster.append(fetch_poster(movie_id))

        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies,recommended_movie_poster

st.title('Movie Recommendation System')

st.header('Please select a movie')

SelectedMov = st.selectbox(
    "Please select a movie",
    movies['title'].values,
)

if st.button("Recommend"):
    names,posters = recommend(SelectedMov)

    col1, col2 , col3, col4, col5 = st.columns(5)
    with col1:

        st.image(posters[0])
        st.text(names[0])

    with col2:

        st.image(posters[1])
        st.text(names[1])

    with col3:

        st.image(posters[2])
        st.text(names[2])

    with col4:

        st.image(posters[3])
        st.text(names[3])

    with col5:

        st.image(posters[4])
        st.text(names[4])