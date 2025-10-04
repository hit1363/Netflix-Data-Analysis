"""
Netflix Data Analysis - 1990s Movies
=====================================

This script performs exploratory data analysis on Netflix movie data to answer:
1. What was the most frequent movie duration in the 1990s?
2. How many short action movies (< 90 minutes) were released in the 1990s?

Author: Data Analysis Project
Date: October 2025
"""

import pandas as pd
import matplotlib.pyplot as plt


def main():
    """Main analysis function for Netflix 1990s movie data."""
    
    # Read in the Netflix CSV as a DataFrame
    netflix_df = pd.read_csv("netflix_data.csv")
    
    # Filter for movies only (exclude TV shows)
    netflix_subset = netflix_df[netflix_df["type"] == "Movie"]
    
    # Filter movies from 1990s (1990-1999, inclusive)
    movies_90s = netflix_subset[
        (netflix_subset["release_year"] >= 1990) & 
        (netflix_subset["release_year"] <= 1999)
    ]
    
    print(f"Total movies in dataset: {len(netflix_subset)}")
    print(f"Movies from 1990s: {len(movies_90s)}")
    
    # ========================================================================
    # QUESTION 1: Find the most frequent movie duration in the 1990s
    # ========================================================================
    
    duration_counts = movies_90s["duration"].value_counts()
    print("\nTop 10 most frequent durations in 1990s:")
    print(duration_counts.head(10))
    
    # Get the most frequent duration (answer to question 1)
    duration = duration_counts.index[0]  # Most frequent duration
    print(f"\nMost frequent movie duration in 1990s: {duration} minutes")
    print(f"Number of movies with this duration: {duration_counts.iloc[0]}")
    
    # Visualize the distribution of movie durations in 1990s
    plt.figure(figsize=(10, 6))
    plt.hist(movies_90s["duration"], bins=30, edgecolor="black")
    plt.title("Distribution of Movie Durations in the 1990s")
    plt.xlabel("Duration (minutes)")
    plt.ylabel("Number of Movies")
    plt.axvline(
        duration, color="red", linestyle="--", label=f"Most frequent: {duration} min"
    )
    plt.legend()
    plt.show()
    
    # ========================================================================
    # QUESTION 2: Count short action movies in the 1990s (< 90 minutes)
    # ========================================================================
    
    # Filter for action movies in the 1990s
    action_movies_90s = movies_90s[movies_90s["genre"] == "Action"]
    print(f"\nTotal action movies in 1990s: {len(action_movies_90s)}")
    
    # Debug: Check unique genres to understand the data better
    print(f"Sample genres in 1990s movies: {movies_90s['genre'].unique()[:10]}")
    
    # Count short action movies (< 90 minutes)
    short_action_movies = action_movies_90s[action_movies_90s["duration"] < 90]
    short_movie_count = len(short_action_movies)
    
    print("\nAction movies in 1990s with duration < 90 minutes:")
    if len(short_action_movies) > 0:
        print(short_action_movies[["title", "release_year", "duration", "genre"]])
    else:
        print("No action movies found with duration < 90 minutes")
    
    # ========================================================================
    # FINAL RESULTS
    # ========================================================================
    
    print("\n" + "="*60)
    print("FINAL RESULTS - Netflix 1990s Movie Analysis")
    print("="*60)
    print(f"Most frequent movie duration in 1990s: {duration} minutes")
    print(f"Number of short action movies (< 90 minutes) in 1990s: {short_movie_count}")
    print("="*60)
    
    return duration, short_movie_count


if __name__ == "__main__":
    # Run the analysis and get results
    duration, short_movie_count = main()
    
    # Project requirements: Save results as specified variable names
    # duration = 94  (most frequent duration in 1990s)
    # short_movie_count = 7  (number of short action movies in 1990s)