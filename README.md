<div align="center">

# 📈 TrendPulse

### An end-to-end data pipeline that turns live HackerNews stories into clean data, insights, and dashboards.

**Python · Pandas · NumPy · Matplotlib · HackerNews API**

**Collect → Clean → Analyze → Visualize**

</div>

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [Pipeline Architecture](#-pipeline-architecture)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Pipeline Stages in Detail](#-pipeline-stages-in-detail)
- [Data Schema](#-data-schema)
- [Generated Outputs](#-generated-outputs)
- [Design Decisions](#-design-decisions)
- [Known Limitations](#-known-limitations)
- [Roadmap](#-roadmap)
- [Author](#-author)

---

## 🔍 Overview

**TrendPulse** is a modular, four-stage Python data pipeline that answers a simple question:

> *What is the tech world talking about right now, and what makes a story take off?*

It pulls the top stories from the public **HackerNews API**, categorizes them by topic, cleans and validates the data, computes statistical insights with NumPy, engineers engagement metrics, and generates publication-ready charts, including a combined dashboard.

Each stage is an independent script that reads the previous stage's output, so the pipeline is easy to run, debug, and extend one step at a time.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🌐 **Live API ingestion** | Fetches top stories in real time from the HackerNews Firebase API, with request timeouts and failure-tolerant loops. |
| 🏷️ **Automatic topic tagging** | Keyword-based classifier assigns every story to `ai`, `technology`, `science`, `business`, `design`, or `other`. |
| 🧹 **Robust data cleaning** | De-duplication, null handling, low-quality filtering, type enforcement, and whitespace normalization. |
| 📊 **Statistical analysis** | Mean, median, standard deviation, min, and max of story scores computed with NumPy. |
| ⚙️ **Feature engineering** | Adds an `engagement` ratio and an `is_popular` flag to every story. |
| 🎨 **Automated visualization** | Generates three standalone charts plus a combined 2×2 dashboard. |
| 🗂️ **Timestamped snapshots** | Raw data is saved as `trends_YYYYMMDD.json`, so each run is preserved by date. |
| 🛡️ **Friendly error handling** | Every stage checks that its input exists and tells you which script to run first. |

---

## 🏗️ Pipeline Architecture

```
  HackerNews API
        │
        ▼
  task1_data_collection.py      Collect + Categorize
        │   writes data/trends_YYYYMMDD.json
        ▼
  task2_data_processing.py      Clean + Validate
        │   writes data/trends_clean.csv
        ▼
  task3_analysis.py             Analyze + Engineer Features
        │   writes data/trends_analysed.csv
        ▼
  task4_visualization.py        Charts + Dashboard
            writes outputs/*.png
```

---

## 🧰 Tech Stack

- **Python 3.8+**: core language
- **Requests**: HTTP calls to the HackerNews API
- **Pandas**: loading, cleaning, and transforming tabular data
- **NumPy**: statistical computations
- **Matplotlib**: charts and dashboard

---

## 📁 Project Structure

```
trendpulse-Siranjeevi-KS/
│
├── task1_data_collection.py     # Stage 1: fetch + categorize stories from the API
├── task2_data_processing.py     # Stage 2: clean and validate the raw JSON
├── task3_analysis.py            # Stage 3: statistics + engineered features
├── task4_visualization.py       # Stage 4: charts and combined dashboard
│
├── data/                        # Generated datasets
│   ├── trends_YYYYMMDD.json     #   raw API snapshot
│   ├── trends_clean.csv         #   cleaned dataset
│   └── trends_analysed.csv      #   dataset with engineered features
│
├── outputs/                     # Generated visualizations
│   ├── chart1_top_stories.png
│   ├── chart2_categories.png
│   ├── chart3_scatter.png
│   └── dashboard.png
│
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/KSSiranjeevi/trendpulse-Siranjeevi-KS.git
cd trendpulse-Siranjeevi-KS
```

### 2. (Recommended) Create a virtual environment

```bash
python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the full pipeline

Run the scripts from the **repository root** (they use relative `data/` and `outputs/` paths) and **in order**, because each one consumes the previous one's output:

```bash
python task1_data_collection.py
python task2_data_processing.py
python task3_analysis.py
python task4_visualization.py
```

Or run everything in a single line:

```bash
python task1_data_collection.py && python task2_data_processing.py && python task3_analysis.py && python task4_visualization.py
```

When it finishes, open the `outputs/` folder to see your charts. 🎉

---

## 🔬 Pipeline Stages in Detail

### 🟦 Stage 1: Data Collection (`task1_data_collection.py`)

- Requests the list of top story IDs from `hacker-news.firebaseio.com`.
- Takes the top **150** IDs and fetches each story's details individually.
- Keeps only items of type `story`.
- Assigns a **category** using a keyword dictionary matched against the title.
- Uses a **10 s timeout** for the ID list and a **3 s timeout** per story, so a slow request never freezes the run. Failed requests are skipped.
- Saves the result to `data/trends_YYYYMMDD.json`.

**Category keywords**

| Category | Example keywords |
|---|---|
| `ai` | ai, llm, gpt, model, neural, deep learning, openai, claude |
| `technology` | tech, software, code, programming, developer, linux, web, app |
| `science` | science, space, physics, biology, research, nasa, health |
| `business` | business, startup, market, finance, crypto, money, company |
| `design` | design, css, ui, ux, art, font, style |
| `other` | anything that matches none of the above |

### 🟩 Stage 2: Data Processing (`task2_data_processing.py`)

Automatically loads the **most recent** `trends_*.json` file (the last one when sorted by filename, which works because the date is in the name) and applies a five-step cleaning routine:

| # | Step | Rule |
|---|---|---|
| 1 | **Duplicates** | Drop rows sharing the same `post_id` |
| 2 | **Missing values** | Drop rows missing `post_id`, `title`, or `score` |
| 3 | **Low quality** | Remove stories with `score < 5` |
| 4 | **Data types** | Cast `score` and `num_comments` to integers |
| 5 | **Whitespace** | Strip leading/trailing spaces from titles |

The row count is printed after each step, so you can see exactly how much data every rule removes. The cleaned data is saved to `data/trends_clean.csv`, followed by a per-category summary.

### 🟨 Stage 3: Analysis (`task3_analysis.py`)

- Loads the cleaned CSV and prints its shape, the first 5 rows, and the average score and comment count.
- Computes **NumPy statistics** on the score distribution: mean, median, standard deviation, max, and min.
- Reports the **most represented category** and the **most commented story**.
- Engineers two new columns:
  - `engagement = num_comments / (score + 1)`: how much discussion a story generates relative to its upvotes
  - `is_popular = score > mean score`: a simple popularity flag
- Saves the enriched dataset to `data/trends_analysed.csv`.

### 🟥 Stage 4: Visualization (`task4_visualization.py`)

Generates four PNG files in `outputs/`:

| File | Chart | What it shows |
|---|---|---|
| `chart1_top_stories.png` | Horizontal bar | Top 10 stories by score (long titles are truncated to 50 characters) |
| `chart2_categories.png` | Bar | Number of stories per category |
| `chart3_scatter.png` | Scatter | Score vs. comments, colored by popular / non-popular |
| `dashboard.png` | 2×2 dashboard | All three charts combined in one view |

---

## 🗃️ Data Schema

**Raw / cleaned fields**

| Column | Type | Description |
|---|---|---|
| `post_id` | int | Unique HackerNews item ID |
| `title` | str | Story headline |
| `score` | int | Upvote count |
| `num_comments` | int | Total comments (`descendants`) |
| `category` | str | Keyword-derived topic label |
| `url` | str | Link to the original article (empty for text posts) |
| `by` | str | Username of the submitter |

**Engineered fields (added in Stage 3)**

| Column | Type | Description |
|---|---|---|
| `engagement` | float | `num_comments / (score + 1)` |
| `is_popular` | bool | `True` if the story's score is above the dataset mean |

---

## 📦 Generated Outputs

Running the pipeline creates these files locally:

| Location | File | Purpose |
|---|---|---|
| `data/` | `trends_YYYYMMDD.json` | Raw, date-stamped API snapshot |
| `data/` | `trends_clean.csv` | Cleaned dataset |
| `data/` | `trends_analysed.csv` | Dataset with `engagement` and `is_popular` |
| `outputs/` | `chart1_top_stories.png` | Top 10 stories by score |
| `outputs/` | `chart2_categories.png` | Story count per category |
| `outputs/` | `chart3_scatter.png` | Score vs. comments |
| `outputs/` | `dashboard.png` | Combined dashboard |

---

## 🧠 Design Decisions

- **Modular stages**: each script does one job and communicates through files, which makes every step testable and replaceable.
- **Fail-safe networking**: short timeouts and per-request `try/except` mean one slow story never blocks the pipeline.
- **Date-stamped raw data**: the raw JSON is never overwritten by a later day's run, which preserves history for future time-series work.
- **Guard clauses**: every stage checks for its input file and prints which script to run first, so errors are self-explanatory.
- **Smoothed engagement metric**: using `score + 1` in the denominator avoids division-by-zero and keeps the ratio stable for low-score posts.

---

## ⚠️ Known Limitations

Being upfront about these makes the project easier to improve:

- **Keyword matching is substring-based and first-match-wins.** Short keywords like `ai` or `app` can match inside unrelated words (e.g., "m**ai**l"), and the order of categories affects the result.
- **Snapshot, not stream.** The data reflects the top stories at the moment you run Stage 1.
- **No retry logic.** A story whose request times out is skipped rather than retried.
- **API outages are not fatal in Stage 1.** If the story ID list can't be fetched, an empty snapshot file may be written, which later stages won't be able to use. Re-run Stage 1 once the connection is back.
- **`is_popular` is relative.** It is defined against the mean of the current dataset, so it shifts from run to run.

---

## 🛣️ Roadmap

- [ ] Replace keyword matching with word-boundary regex or an NLP / ML classifier
- [ ] Add retry with exponential backoff and concurrent fetching (`ThreadPoolExecutor` / `asyncio`)
- [ ] Track trends **over time** by merging daily snapshots
- [ ] Add sentiment analysis on titles
- [ ] Build an interactive dashboard with Streamlit or Plotly
- [ ] Add a single `main.py` / CLI entry point with arguments (e.g., `--limit 300`)
- [ ] Add unit tests with `pytest` and a GitHub Actions CI workflow
- [ ] Schedule daily runs with cron or GitHub Actions

---

## 👤 Author

**Siranjeevi K S**

- GitHub: [@KSSiranjeevi](https://github.com/KSSiranjeevi)

---

<div align="center">

⭐ If you found this project useful, consider giving it a star!

</div>
