import os
import json
import time
from datetime import datetime
import requests

# Keyword dictionary to map stories into categories
CATEGORY_KEYWORDS = {
    "ai": ["ai", "llm", "gpt", "model", "neural", "deep learning", "openai", "claude"],
    "technology": ["tech", "software", "code", "programming", "developer", "linux", "web", "app"],
    "science": ["science", "space", "physics", "biology", "research", "nasa", "health"],
    "business": ["business", "startup", "market", "finance", "crypto", "money", "company"],
    "design": ["design", "css", "ui", "ux", "art", "font", "style"]
}

def categorize_title(title):
    """Assign a category based on keywords in the story title."""
    title_lower = title.lower()
    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if keyword in title_lower:
                return category
    return "other"

def fetch_top_stories(limit=100):
    """Fetch top stories from Hacker News API with proper timeouts."""
    print("Fetching top story IDs from HackerNews API...")
    top_stories_url = "https://hacker-news.firebaseio.com/v0/topstories.json"
    
    try:
        response = requests.get(top_stories_url, timeout=10)
        story_ids = response.json()[:limit]  # Limit to top 100 stories to prevent hanging
    except Exception as e:
        print(f"Error fetching top story IDs: {e}")
        return []

    print("Fetching story details and assigning categories...")
    stories = []

    for story_id in story_ids:
        item_url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"
        try:
            # Added a short 3-second timeout so it never hangs indefinitely
            res = requests.get(item_url, timeout=3)
            if res.status_code == 200:
                data = res.json()
                if data and data.get("type") == "story":
                    title = data.get("title", "")
                    story_obj = {
                        "post_id": data.get("id"),
                        "title": title,
                        "score": data.get("score", 0),
                        "num_comments": data.get("descendants", 0),
                        "category": categorize_title(title),
                        "url": data.get("url", ""),
                        "by": data.get("by", "")
                    }
                    stories.append(story_obj)
        except requests.exceptions.RequestException:
            continue  # Skip any single story request that times out

    return stories

def main():
    stories = fetch_top_stories(limit=150)

    # Create data directory if it doesn't exist
    os.makedirs("data", exist_ok=True)

    # Generate filename with current date format (e.g., trends_20260901.json)
    date_str = datetime.now().strftime("%Y%m%d")
    output_path = f"data/trends_{date_str}.json"

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(stories, f, indent=4)

    print(f"Collected {len(stories)} stories. Saved to {output_path}")

if __name__ == "__main__":
    main()