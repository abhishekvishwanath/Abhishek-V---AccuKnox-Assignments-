"""Anime Recommendation System - User Based Collaborative Filtering.

Dataset: Kaggle "Anime Recommendations Database" (anime.csv, rating.csv).
A small sample of both files is included in data/ so the app runs out of the box.
Run: streamlit run PS1_Q4_Most_Complex_Python_Code.py
"""
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.metrics.pairwise import cosine_similarity


@st.cache_data
def load_data(anime_path="data/anime.csv", rating_path="data/rating.csv"):
    anime_df = pd.read_csv(anime_path)
    rating_df = pd.read_csv(rating_path)
    rating_df = rating_df[rating_df.user_id <= 10000]
    rating_df["rating"] = rating_df["rating"].replace(-1, np.nan)  # -1 = watched but not rated
    rating_df = rating_df.drop_duplicates(["user_id", "anime_id"])
    user_item_matrix = rating_df.pivot(index="user_id", columns="anime_id", values="rating")
    user_similarity = cosine_similarity(user_item_matrix.fillna(0))
    return anime_df, user_item_matrix, user_similarity


def get_similar_users(user_id, user_item_matrix, user_similarity, n=5):
    """Get top n similar users with their similarity scores"""
    pos = user_item_matrix.index.get_loc(user_id)
    similar_users = sorted(enumerate(user_similarity[pos]), key=lambda x: x[1], reverse=True)
    # Skip the user themselves and keep the top n
    return [(user_item_matrix.index[idx], score)
            for idx, score in similar_users if idx != pos][:n]


def user_based_recommendations(user_id, user_item_matrix, user_similarity, n=5):
    """Recommend anime that similar users rated >= 6 and the target user hasn't rated"""
    pos = user_item_matrix.index.get_loc(user_id)
    similar_users = sorted(enumerate(user_similarity[pos]), key=lambda x: x[1], reverse=True)
    already_rated = set(user_item_matrix.loc[user_id].dropna().index)

    recommended_anime = []
    for idx, score in similar_users:
        if idx == pos:
            continue
        rated_anime = user_item_matrix.iloc[idx]
        liked = rated_anime[rated_anime >= 6].index
        for anime in liked:
            if anime not in already_rated and anime not in recommended_anime:
                recommended_anime.append(anime)
        if len(recommended_anime) >= n:
            break
    return recommended_anime[:n]


anime_df, user_item_matrix, user_similarity = load_data()

st.set_page_config(page_title="Anime Recommender", layout="wide")
st.title("🎎 Anime Recommendation System - User Based Collaborative Filtering")

with st.sidebar:
    st.header("Configuration")
    ui_user_id = st.number_input("User ID", min_value=1, value=9, step=1)
    n_recs = st.number_input("Number of recommendations", min_value=1, value=5, step=1)
    run_btn = st.button("Run Recommendation")

if run_btn:
    if int(ui_user_id) not in user_item_matrix.index:
        st.error(f"User ID {int(ui_user_id)} not found in the dataset.")
    else:
        recs = user_based_recommendations(int(ui_user_id), user_item_matrix, user_similarity, n=int(n_recs))
        similar_users = get_similar_users(int(ui_user_id), user_item_matrix, user_similarity, n=5)

        st.subheader("Recommendations")
        if not recs:
            st.info("No recommendations for the selected user/settings.")
        for aid in recs:
            match = anime_df.loc[anime_df["anime_id"] == aid, "name"]
            name = match.values[0] if len(match) else f"Anime ID {aid}"
            st.write(f"- {name}")

        st.subheader("Top 5 Similar Users")
        if not similar_users:
            st.info("No similar users found.")
        for user_id_sim, similarity_score in similar_users:
            st.write(f"- User ID: {user_id_sim}, Similarity Score: {similarity_score:.4f}")
