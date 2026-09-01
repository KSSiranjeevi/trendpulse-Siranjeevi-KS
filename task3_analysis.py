import os
import pandas as pd
import numpy as np

def analyze_trending_data():
    csv_file_path = "data/trends_clean.csv"
    
    # Check if the clean CSV exists from Task 2
    if not os.path.exists(csv_file_path):
        print(f"Error: {csv_file_path} not found. Please run task2_data_processing.py first.")
        return

    # ----------------------------------------------------
    # Task 1: Load and Explore (4 marks)
    # ----------------------------------------------------
    # Load cleaned CSV into a Pandas DataFrame
    df = pd.read_csv(csv_file_path)

    # Print shape (rows and columns)
    print(f"Loaded data: {df.shape}\n")

    # Print first 5 rows
    print("First 5 rows:")
    print(df.head(), "\n")

    # Calculate and print overall averages across all stories
    avg_score_df = df["score"].mean()
    avg_comments_df = df["num_comments"].mean()
    print(f"Average score   : {int(round(avg_score_df)):,}")
    print(f"Average comments: {int(round(avg_comments_df)):,}\n")

    # ----------------------------------------------------
    # Task 2: Basic Analysis with NumPy (8 marks)
    # ----------------------------------------------------
    # Convert score series into a NumPy array for calculations
    scores_array = df["score"].to_numpy()

    # NumPy calculations
    mean_score = np.mean(scores_array)
    median_score = np.median(scores_array)
    std_score = np.std(scores_array)
    max_score = np.max(scores_array)
    min_score = np.min(scores_array)

    print("--- NumPy Stats ---")
    print(f"Mean score     : {int(round(mean_score)):,}")
    print(f"Median score   : {int(round(median_score)):,}")
    print(f"Std deviation  : {int(round(std_score)):,}")
    print(f"Max score      : {int(max_score):,}")
    print(f"Min score      : {int(min_score):,}\n")

    # Which category has the most stories?
    category_counts = df["category"].value_counts()
    top_category = category_counts.idxmax()
    top_category_count = category_counts.max()
    print(f"Most stories in: {top_category} ({top_category_count} stories)\n")

    # Which story has the most comments?
    most_commented_idx = df["num_comments"].idxmax()
    most_commented_story = df.loc[most_commented_idx]
    title = most_commented_story["title"]
    comment_count = most_commented_story["num_comments"]

    print(f'Most commented story: "{title}" – {comment_count:,} comments\n')

    # ----------------------------------------------------
    # Task 3: Add New Columns (5 marks)
    # ----------------------------------------------------
    # Column 1: engagement = num_comments / (score + 1)
    df["engagement"] = df["num_comments"] / (df["score"] + 1)

    # Column 2: is_popular = True if score > average score, else False
    df["is_popular"] = df["score"] > mean_score

    # ----------------------------------------------------
    # Task 4: Save the Result (3 marks)
    # ----------------------------------------------------
    output_file = "data/trends_analysed.csv"
    df.to_csv(output_file, index=False)

    print(f"Saved to {output_file}")

if __name__ == "__main__":
    analyze_trending_data()