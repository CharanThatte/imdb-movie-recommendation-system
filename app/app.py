import streamlit as st
from model.recommendation import recommend_movies

# Page configuration
st.set_page_config(
    page_title="IMDb Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# App Title
st.title("🎬 IMDb Movie Recommendation System")

st.markdown("""
Find movies based on **storyline similarity** using  
**NLP + TF-IDF + Cosine Similarity**
""")

# User input box
user_input = st.text_area(
    "Enter Movie Storyline",
    placeholder="Example: A young wizard studies magic at a magical school and fights dark forces..."
)

# Recommendation button
if st.button("🔍 Recommend Movies"):

    if user_input.strip() == "":
        st.warning("⚠ Please enter a movie storyline.")
    else:

        results = recommend_movies(user_input)

        st.subheader("🎥 Recommended Movies")

        # Create 2 columns layout
        cols = st.columns(2)

        for i, (_, row) in enumerate(results.iterrows()):

            with cols[i % 2]:

                # Show poster only if available
                if "Poster" in row and row["Poster"]:
                    st.image(row["Poster"], width=220)

                # Movie title
                st.markdown(f"### 🎬 {row['Movie Name']}")

                # Storyline
                st.write(row["Storyline"])

                st.markdown("---")

# Footer
st.markdown("""
---
Built with ❤️ using **Python, NLP, TF-IDF, Cosine Similarity and Streamlit**
""")