import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
df = pd.read_csv("data/movies_2024.csv")

# Fill empty values
df["Storyline"] = df["Storyline"].fillna("")

# TF-IDF vectorization
vectorizer = TfidfVectorizer(stop_words="english")

tfidf_matrix = vectorizer.fit_transform(df["Storyline"])

# Recommendation function
def recommend_movies(user_story):

    user_vector = vectorizer.transform([user_story])

    similarity_scores = cosine_similarity(user_vector, tfidf_matrix)

    scores = similarity_scores.flatten()

    top_indices = scores.argsort()[-5:][::-1]

    return df.iloc[top_indices]