import os
import pandas as pd
import matplotlib.pyplot as plt

def generate_visualizations():
    # ----------------------------------------------------
    # Task 1: Setup (2 marks)
    # ----------------------------------------------------
    csv_file_path = "data/trends_analysed.csv"
    
    # Load data from Task 3
    if not os.path.exists(csv_file_path):
        print(f"Error: {csv_file_path} not found. Please run task3_analysis.py first.")
        return
        
    df = pd.read_csv(csv_file_path)

    # Create outputs folder if it doesn't exist
    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)

    # Helper function to shorten titles longer than 50 characters
    def shorten_title(t):
        return t if len(str(t)) <= 50 else str(t)[:47] + "..."

    # ----------------------------------------------------
    # Task 2: Chart 1 - Top 10 Stories by Score (6 marks)
    # ----------------------------------------------------
    plt.figure(figsize=(10, 6))
    top_10 = df.nlargest(10, "score").sort_values(by="score", ascending=True)
    shortened_titles = top_10["title"].apply(shorten_title)

    plt.barh(shortened_titles, top_10["score"], color="skyblue", edgecolor="black")
    plt.title("Top 10 Stories by Score", fontsize=14, fontweight="bold")
    plt.xlabel("Score", fontsize=12)
    plt.ylabel("Story Title", fontsize=12)
    plt.tight_layout()
    
    # Save before showing
    chart1_path = os.path.join(output_dir, "chart1_top_stories.png")
    plt.savefig(chart1_path)
    plt.close()
    print(f"Saved: {chart1_path}")

    # ----------------------------------------------------
    # Task 3: Chart 2 - Stories per Category (6 marks)
    # ----------------------------------------------------
    plt.figure(figsize=(8, 5))
    category_counts = df["category"].value_counts()
    colors = ["#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8172B3"]

    plt.bar(category_counts.index, category_counts.values, color=colors[:len(category_counts)], edgecolor="black")
    plt.title("Number of Stories per Category", fontsize=14, fontweight="bold")
    plt.xlabel("Category", fontsize=12)
    plt.ylabel("Story Count", fontsize=12)
    plt.tight_layout()
    
    # Save before showing
    chart2_path = os.path.join(output_dir, "chart2_categories.png")
    plt.savefig(chart2_path)
    plt.close()
    print(f"Saved: {chart2_path}")

    # ----------------------------------------------------
    # Task 4: Chart 3 - Score vs Comments (6 marks)
    # ----------------------------------------------------
    plt.figure(figsize=(8, 6))
    
    popular_mask = df["is_popular"] == True
    non_popular_mask = df["is_popular"] == False

    plt.scatter(df.loc[popular_mask, "score"], df.loc[popular_mask, "num_comments"], 
                color="crimson", label="Popular", alpha=0.7, edgecolors="k")
    plt.scatter(df.loc[non_popular_mask, "score"], df.loc[non_popular_mask, "num_comments"], 
                color="steelblue", label="Non-Popular", alpha=0.7, edgecolors="k")

    plt.title("Score vs Comments", fontsize=14, fontweight="bold")
    plt.xlabel("Score", fontsize=12)
    plt.ylabel("Number of Comments", fontsize=12)
    plt.legend(title="Story Status")
    plt.tight_layout()
    
    # Save before showing
    chart3_path = os.path.join(output_dir, "chart3_scatter.png")
    plt.savefig(chart3_path)
    plt.close()
    print(f"Saved: {chart3_path}")

    # ----------------------------------------------------
    # Bonus: Combined Dashboard (+3 marks)
    # ----------------------------------------------------
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle("TrendPulse Dashboard", fontsize=18, fontweight="bold")

    # Plot 1 (Top Left): Horizontal Bar
    axes[0, 0].barh(shortened_titles, top_10["score"], color="skyblue", edgecolor="black")
    axes[0, 0].set_title("Top 10 Stories by Score")
    axes[0, 0].set_xlabel("Score")

    # Plot 2 (Top Right): Category Bar Chart
    axes[0, 1].bar(category_counts.index, category_counts.values, color=colors[:len(category_counts)], edgecolor="black")
    axes[0, 1].set_title("Stories per Category")
    axes[0, 1].set_xlabel("Category")
    axes[0, 1].set_ylabel("Story Count")

    # Plot 3 (Bottom Left): Scatter Plot
    axes[1, 0].scatter(df.loc[popular_mask, "score"], df.loc[popular_mask, "num_comments"], 
                       color="crimson", label="Popular", alpha=0.7)
    axes[1, 0].scatter(df.loc[non_popular_mask, "score"], df.loc[non_popular_mask, "num_comments"], 
                       color="steelblue", label="Non-Popular", alpha=0.7)
    axes[1, 0].set_title("Score vs Comments")
    axes[1, 0].set_xlabel("Score")
    axes[1, 0].set_ylabel("Number of Comments")
    axes[1, 0].legend()

    # Turn off unused 4th subplot window (Bottom Right)
    axes[1, 1].axis("off")

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    
    dashboard_path = os.path.join(output_dir, "dashboard.png")
    plt.savefig(dashboard_path)
    plt.close()
    print(f"Saved Bonus Dashboard: {dashboard_path}")

if __name__ == "__main__":
    generate_visualizations()