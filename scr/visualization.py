"""
src/visualization.py
Helper plotting functions for EDA and the Streamlit app.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Optional

sns.set(style="whitegrid")

def plot_type_distribution(df: pd.DataFrame, figsize=(8,5)):
    if "type" not in df.columns:
        return None
    counts = df["type"].value_counts()
    fig, ax = plt.subplots(figsize=figsize)
    sns.barplot(x=counts.index, y=counts.values, ax=ax)
    ax.set_xlabel("Type")
    ax.set_ylabel("Count")
    ax.set_title("Distribution of Content by Type")
    return fig

def plot_top_genres(df: pd.DataFrame, top_n=10, figsize=(10,6)):
    if "listed_in" not in df.columns:
        return None
    listed = df["listed_in"].dropna().astype(str).apply(lambda x: [g.strip() for g in x.split(",")])
    all_genres = sum(listed.tolist(), [])
    counts = pd.Series(all_genres).value_counts().head(top_n)
    fig, ax = plt.subplots(figsize=figsize)
    sns.barplot(x=counts.values, y=counts.index, ax=ax)
    ax.set_title(f"Top {top_n} Genres")
    ax.set_xlabel("Count")
    ax.set_ylabel("Genre")
    return fig

def plot_titles_per_year(df: pd.DataFrame, figsize=(12,5)):
    if "date_added" not in df.columns:
        return None
    tmp = df.dropna(subset=['date_added']).copy()
    tmp['year_added'] = tmp['date_added'].dt.year
    year_counts = tmp['year_added'].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=figsize)
    ax.plot(year_counts.index, year_counts.values, marker='o')
    ax.set_title("Titles Added per Year")
    ax.set_xlabel("Year")
    ax.set_ylabel("Count")
    ax.grid(True)
    return fig
