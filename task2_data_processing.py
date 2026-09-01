import os
import glob
import pandas as pd

def process_and_clean_data():
    # ----------------------------------------------------
    # Task 1: Load the JSON File (4 marks)
    # ----------------------------------------------------
    # Find the latest JSON file in the data/ folder
    json_files = glob.glob("data/trends_*.json")
    
    if not json_files:
        print("Error: No trends JSON file found in data/ folder. Please run task1_data_collection.py first.")
        return

    # Sort files to pick the latest created JSON file
    json_file_path = sorted(json_files)[-1]
    
    # Load JSON file into a Pandas DataFrame
    df = pd.read_json(json_file_path)
    
    # Print initial row count matching expected output style
    print(f"Loaded {len(df)} stories from {json_file_path}\n")

    # ----------------------------------------------------
    # Task 2: Clean the Data (10 marks)
    # ----------------------------------------------------
    
    # 1. Duplicates — remove any rows with the same post_id
    df = df.drop_duplicates(subset=["post_id"])
    print(f"After removing duplicates: {len(df)}")

    # 2. Missing values — drop rows where post_id, title, or score is missing
    df = df.dropna(subset=["post_id", "title", "score"])
    print(f"After removing nulls: {len(df)}")

    # 3. Low quality — remove stories where score is less than 5
    df = df[df["score"] >= 5]
    print(f"After removing low scores: {len(df)}\n")

    # 4. Data types — make sure score and num_comments are integers
    df["score"] = df["score"].fillna(0).astype(int)
    df["num_comments"] = df["num_comments"].fillna(0).astype(int)

    # 5. Whitespace — strip extra spaces from the title column
    df["title"] = df["title"].astype(str).str.strip()

    # ----------------------------------------------------
    # Task 3: Save as CSV & Print Summary (6 marks)
    # ----------------------------------------------------
    output_csv_path = "data/trends_clean.csv"
    
    # Ensure data directory exists
    os.makedirs("data", exist_ok=True)
    
    # Save the cleaned DataFrame to CSV
    df.to_csv(output_csv_path, index=False)
    print(f"Saved {len(df)} rows to {output_csv_path}\n")

    # Print stories per category summary
    print("Stories per category:")
    category_counts = df["category"].value_counts()
    for cat, count in category_counts.items():
        print(f"  {cat:<15} {count}")

if __name__ == "__main__":
    process_and_clean_data()