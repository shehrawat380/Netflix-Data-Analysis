import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

st.set_page_config(page_title="Netflix Data Analysis", layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv("data/netflix_titles.csv")

data = load_data()

st.title("📺 Netflix Data Cleaning, Analysis & Visualization")

st.sidebar.header("Filters")
content_type = st.sidebar.multiselect("Select Content Type", data["type"].unique(), default=data["type"].unique())
country = st.sidebar.multiselect("Select Country", data["country"].dropna().unique(), default=["India","United States"])

filtered_data = data[(data["type"].isin(content_type)) & (data["country"].isin(country))]

st.subheader("Dataset Preview")
st.dataframe(filtered_data.head(20))

# --- Visualization 1: Movies vs TV Shows ---
st.subheader("Distribution of Content by Type")
fig, ax = plt.subplots()
sns.countplot(x="type", data=filtered_data, palette="Set2", ax=ax)
st.pyplot(fig)

# --- Visualization 2: Top 10 Genres ---
st.subheader("Top 10 Genres")
all_genres = sum(filtered_data['listed_in'].dropna().apply(lambda x: x.split(',')).tolist(), [])
genre_counts = pd.Series(all_genres).value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(x=genre_counts.values, y=genre_counts.index, palette="Set3", ax=ax)
st.pyplot(fig)

# --- Visualization 3: Word Cloud of Titles ---
st.subheader("Word Cloud of Movie Titles")
titles = filtered_data[filtered_data["type"]=="Movie"]["title"].dropna()
wordcloud = WordCloud(width=800, height=400, background_color="black").generate(" ".join(titles))
fig, ax = plt.subplots(figsize=(10,6))
ax.imshow(wordcloud, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)
