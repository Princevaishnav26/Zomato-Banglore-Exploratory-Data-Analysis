# Zomato Bangalore — Exploratory Data Analysis

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?style=flat-square&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-informational?style=flat-square)](https://matplotlib.org/)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

A modular Python pipeline that cleans the raw Zomato Bangalore dataset (~51,700 restaurant listings) and generates five analytical visualizations covering location density, rating distributions, pricing patterns, and online-order behavior.

---

## Table of Contents

- [Overview](#overview)
- [Key Findings](#key-findings)
- [Visualizations](#visualizations)
- [Pipeline Architecture](#pipeline-architecture)
- [Project Structure](#project-structure)
- [Dataset](#dataset)
- [Installation](#installation)
- [Usage](#usage)
- [Module Reference](#module-reference)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

The Zomato Bangalore dataset is a widely used benchmark for restaurant analytics, but its raw form is not analysis-ready. Ratings are stored as strings (`"4.1/5"`, `"NEW"`, `"-"`), costs include comma-formatted numbers (`"1,200"`), and several columns carry no analytical value. This project resolves those issues through a sequential cleaning pipeline, then answers five concrete business questions through visualization.

**Questions addressed:**

| # | Question | Chart Type |
|---|----------|------------|
| 1 | Which neighborhoods have the highest restaurant density? | Horizontal bar |
| 2 | How are restaurant ratings distributed across the city? | Histogram |
| 3 | Do restaurants accepting online orders receive higher ratings? | Bar with annotations |
| 4 | Is there a relationship between price and rating? | Scatter plot |
| 5 | Which restaurant categories command the highest average spend? | Horizontal bar |

---

## Key Findings

- **BTM, Koramangala, and Indiranagar** are the top three neighborhoods by restaurant count, reflecting their commercial density.
- **Ratings cluster between 3.5 and 4.2**, with the distribution skewed slightly right — most restaurants are rated above average.
- **Restaurants that accept online orders score ~0.3 points higher** on average than those that do not, suggesting a correlation between digital adoption and customer satisfaction.
- **Price and rating show a weak positive correlation** — high-end restaurants tend to rate marginally better, but mid-range restaurants are highly competitive.
- **Fine Dining and Casual Dining categories** have the highest average cost for two, while Dessert and Beverage outlets are the most affordable.

---

## Visualizations

### Top 10 Locations by Restaurant Count
![Top Locations](images/top_locations.png)

### Distribution of Restaurant Ratings
![Rating Distribution](images/rating_distributions.png)

### Mean Rating — Online Order vs. No Online Order
![Online Order vs Rating](images/online_order_vs_rate.png)

### Approximate Cost vs. Rating
![Cost vs Rating](images/cost_vs_rating.png)

### Average Cost by Restaurant Type
![Type vs Cost](images/type_vs_cost.png)

---

## Pipeline Architecture

```mermaid
flowchart TD
    A["zomato.csv\n~51,700 rows × 17 cols"] --> B["column_drop()\nRemove 5 non-analytical columns"]
    B --> C["clean_rate()\nParse string ratings to float"]
    C --> D["clean_approx_cost()\nRemove commas, cast to float"]
    D --> E["clean_rest_type / clean_location / clean_cuisines\nDrop rows with nulls in key fields"]
    E --> F["cleaned_zomato.csv\n~45,600 rows × 12 cols"]
    E --> G["5 visualization functions\nSave PNGs to images/"]
```

**Row retention:** ~88% of raw rows survive cleaning. The primary source of row loss (~5,700 rows) is the `rate` column, which contains `"NEW"` and `"-"` entries for unrated restaurants.

---

## Project Structure

```
.
├── main.py              # Entry point — orchestrates cleaning and visualization
├── cleaning.py          # All data cleaning and aggregation functions
├── visualization.py     # All chart-generation functions
├── zomato.csv           # Raw dataset (not tracked — see .gitignore)
├── data/
│   └── cleaned_zomato.csv   # Output of the cleaning pipeline
└── images/
    ├── top_locations.png
    ├── rating_distributions.png
    ├── online_order_vs_rate.png
    ├── cost_vs_rating.png
    └── type_vs_cost.png
```

---

## Dataset

| Property | Value |
|----------|-------|
| Source | [Zomato Bangalore Restaurants — Kaggle](https://www.kaggle.com/datasets/himanshupoddar/zomato-bangalore-restaurants) |
| Raw rows | ~51,717 |
| Raw columns | 17 |
| Cleaned rows | ~45,600 |
| Cleaned columns | 12 |
| File size | ~574 MB (raw) |

### Schema — Raw vs. Cleaned

| Column | Raw Type | Cleaned Type | Notes |
|--------|----------|-------------|-------|
| `name` | str | str | Unchanged |
| `online_order` | str | str | `Yes` / `No` |
| `book_table` | str | str | `Yes` / `No` |
| `rate` | str | **float** | Parsed from `"4.1/5"`; `"NEW"` and `"-"` dropped |
| `votes` | int | int | Unchanged |
| `location` | str | str | Rows with nulls dropped |
| `rest_type` | str | str | Rows with nulls dropped |
| `cuisines` | str | str | Rows with nulls dropped |
| `approx_cost(for two people)` | str | **float** | Commas removed, cast to float |
| `reviews_list` | str | str | Retained as-is |
| `listed_in(type)` | str | str | Unchanged |
| `listed_in(city)` | str | str | Unchanged |
| `url` | str | — | Dropped |
| `address` | str | — | Dropped (redundant with `location`) |
| `phone` | str | — | Dropped |
| `dish_liked` | str | — | Dropped (sparse) |
| `menu_item` | str | — | Dropped (mostly empty) |

---

## Installation

**Prerequisites:** Python 3.8+

```bash
# 1. Clone the repository
git clone https://github.com/Princevaishnav26/Zomato-Banglore-Exploratory-Data-Analysis.git
cd Zomato-Banglore-Exploratory-Data-Analysis

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate        # macOS / Linux
# venv\Scripts\activate          # Windows

# 3. Install dependencies
pip install pandas numpy matplotlib
```

> **Note:** `zomato.csv` is excluded from version control due to its size (~574 MB). Download it from [Kaggle](https://www.kaggle.com/datasets/himanshupoddar/zomato-bangalore-restaurants) and place it in the project root before running.

---

## Usage

```bash
python main.py
```

The script will:

1. Load `zomato.csv`
2. Apply all cleaning transformations sequentially
3. Write the cleaned dataset to `data/cleaned_zomato.csv`
4. Generate all five charts and save them to `images/`
5. Display each chart interactively

**Headless / server environments:**

```bash
MPLBACKEND=Agg python main.py
```

---

## Module Reference

### `cleaning.py`

| Function | Description |
|----------|-------------|
| `load_data()` | Reads `zomato.csv` into a DataFrame |
| `column_drop(df)` | Drops `url`, `address`, `phone`, `dish_liked`, `menu_item` |
| `clean_rate(df)` | Replaces `"NEW"` / `"-"` with `NaN`, strips `"/5"`, casts to `float` |
| `clean_approx_cost(df)` | Removes comma separators, casts to `float`, drops nulls |
| `clean_rest_type(df)` | Drops rows where `rest_type` is null |
| `clean_location(df)` | Drops rows where `location` is null |
| `clean_cuisines(df)` | Drops rows where `cuisines` is null |
| `get_top_locations(df)` | Returns top 10 locations by restaurant count |
| `online_order_vs_rate(df)` | Returns mean rating grouped by `online_order` |

### `visualization.py`

| Function | Output |
|----------|--------|
| `top_locations_bar(df)` | `images/top_locations.png` — horizontal bar of top 10 locations |
| `rating_distribution_histogram(df)` | `images/rating_distributions.png` — 20-bin rating histogram |
| `online_order_vs_rate_bar(df)` | `images/online_order_vs_rate.png` — annotated bar comparing mean ratings |
| `cost_vs_rating_scatter(df)` | `images/cost_vs_rating.png` — scatter with alpha=0.3 for density |
| `type_vs_cost_barh(df)` | `images/type_vs_cost.png` — horizontal bar of mean cost per type |

---

## Roadmap

- [ ] Add `requirements.txt` with pinned dependency versions
- [ ] Write `pytest` unit tests for all cleaning functions
- [ ] Detect and handle duplicate restaurant entries
- [ ] Normalize inconsistent cuisine labels
- [ ] Replace static charts with interactive Plotly visualizations
- [ ] Add sentiment analysis on `reviews_list`
- [ ] Map restaurant density geographically using Folium
- [ ] Add CLI interface via `argparse` for configurable input/output paths

---

