<div align="center">

# 🍽️ Zomato Data Cleaning & Visualization Pipeline

**An end-to-end Python pipeline for cleaning, transforming, and visualizing the Zomato Bangalore restaurant dataset (~51,000+ restaurants).**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-1.x-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-11557C?style=for-the-badge)
![License](https://img.shields.io/badge/License-Educational-green?style=for-the-badge)

[Getting Started](#-getting-started) •
[Architecture](#-architecture) •
[Data Pipeline](#-data-pipeline) •
[Visualizations](#-visualizations-generated) •
[Contributing](#-contributing)

</div>

---

## 📋 Table of Contents

- [Project Overview](#-project-overview)
- [Key Features](#-key-features)
- [Architecture](#-architecture)
- [Project Structure](#-project-structure)
- [Data Pipeline](#-data-pipeline)
  - [High-Level Process Flow](#high-level-process-flow)
  - [Data Cleaning Flow](#data-cleaning-flow)
  - [Visualization Generation Flow](#visualization-generation-flow)
- [Dataset Details](#-dataset-details)
  - [Raw Dataset Schema](#raw-dataset-schema)
  - [Columns Dropped During Cleaning](#columns-dropped-during-cleaning)
  - [Cleaned Dataset Schema](#cleaned-dataset-schema)
- [Getting Started](#-getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Running the Pipeline](#running-the-pipeline)
- [Module Reference](#-module-reference)
  - [main.py](#mainpy---orchestrator)
  - [cleaning.py](#cleaningpy---data-cleaning-engine)
  - [visualization.py](#visualizationpy---chart-generation-engine)
- [Visualizations Generated](#-visualizations-generated)
- [Data Cleaning Methodology](#-data-cleaning-methodology)
- [Future Roadmap](#-future-roadmap)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🎯 Project Overview

This project provides a **modular, reproducible data pipeline** for exploring the Zomato Bangalore restaurant ecosystem. The Zomato dataset is one of the most comprehensive restaurant datasets available, covering **~51,000+ restaurant listings** in Bangalore, India, with information about ratings, costs, cuisines, locations, and more.

The pipeline is split into two distinct phases:

1. **Data Cleaning & Transformation** — Dropping irrelevant columns, parsing ratings, normalizing costs, and removing incomplete records.
2. **Exploratory Data Visualization** — Generating five publication-ready charts that reveal patterns in restaurant distribution, rating behavior, pricing, and online ordering trends.

### What Questions Does This Project Answer?

| # | Question | Visualization |
|---|----------|---------------|
| 1 | Which neighborhoods have the highest restaurant density? | Horizontal Bar Chart |
| 2 | What does the distribution of restaurant ratings look like? | Histogram |
| 3 | Do restaurants that accept online orders have higher ratings? | Grouped Bar Chart |
| 4 | Is there a correlation between cost and rating? | Scatter Plot |
| 5 | Which restaurant types are the most expensive? | Horizontal Bar Chart |

---

## ✨ Key Features

- **🧹 Automated Data Cleaning** — Handles messy real-world data: string-encoded ratings (`"4.1/5"`, `"NEW"`, `"-"`), comma-separated costs, and missing values across multiple columns.
- **📊 Five Distinct Visualizations** — Covers geographical distribution, rating analysis, online ordering behavior, cost-rating correlation, and type-based cost comparison.
- **🧩 Modular Design** — Cleaning logic, visualization logic, and orchestration are cleanly separated into dedicated modules.
- **💾 Persistent Output** — Both the cleaned dataset (CSV) and all charts (PNG) are saved to disk for downstream use.
- **🔄 Reproducible** — Running `python main.py` produces identical results from the same raw data every time.

---

## 🏗️ Architecture

The project follows a simple **Extract → Transform → Visualize** architecture with clear module separation:

```mermaid
graph LR
    subgraph Input
        A[("🗄️ zomato.csv<br/>Raw Dataset<br/>~51K rows × 17 cols")]
    end

    subgraph Processing ["Processing (Python)"]
        B["🎯 main.py<br/>Orchestrator"]
        C["🧹 cleaning.py<br/>Data Cleaning Engine"]
        D["📊 visualization.py<br/>Chart Generator"]
    end

    subgraph Output
        E[("💾 data/<br/>cleaned_zomato.csv")]
        F["🖼️ images/<br/>5 PNG Charts"]
    end

    A --> B
    B --> C
    C --> B
    B --> E
    B --> D
    D --> F

    style A fill:#ff6b6b,stroke:#c0392b,color:#fff
    style B fill:#4ecdc4,stroke:#1abc9c,color:#fff
    style C fill:#45b7d1,stroke:#2980b9,color:#fff
    style D fill:#f9ca24,stroke:#f39c12,color:#333
    style E fill:#a29bfe,stroke:#6c5ce7,color:#fff
    style F fill:#fd79a8,stroke:#e84393,color:#fff
```

### Module Dependency Graph

```mermaid
graph TD
    MAIN["main.py"] -->|imports| CLEAN["cleaning.py"]
    MAIN -->|imports| VIZ["visualization.py"]
    VIZ -->|imports| CLEAN

    CLEAN -->|uses| PD["pandas"]
    CLEAN -->|uses| NP["numpy"]
    VIZ -->|uses| PLT["matplotlib.pyplot"]

    style MAIN fill:#2d3436,stroke:#636e72,color:#dfe6e9
    style CLEAN fill:#0984e3,stroke:#74b9ff,color:#fff
    style VIZ fill:#e17055,stroke:#fab1a0,color:#fff
    style PD fill:#00b894,stroke:#55efc4,color:#fff
    style NP fill:#00b894,stroke:#55efc4,color:#fff
    style PLT fill:#00b894,stroke:#55efc4,color:#fff
```

---

## 📁 Project Structure

```
project_2/
│
├── main.py                        # Pipeline orchestrator — entry point
├── cleaning.py                    # Data cleaning & transformation functions
├── visualization.py               # Chart generation functions
│
├── zomato.csv                     # Raw Zomato dataset (~574 MB, ~51K rows)
│
├── data/
│   └── cleaned_zomato.csv         # Cleaned output dataset
│
├── images/
│   ├── top_locations.png          # Top 10 restaurant locations
│   ├── rating_distributions.png   # Rating distribution histogram
│   ├── online_order_vs_rate.png   # Online order vs. rating comparison
│   ├── cost_vs_rating.png         # Cost–rating scatter plot
│   └── type_vs_cost.png           # Restaurant type vs. average cost
│
└── README.md                      # This file
```

---

## 🔄 Data Pipeline

### High-Level Process Flow

This diagram shows the complete end-to-end execution flow when `python main.py` is run:

```mermaid
flowchart TD
    START(["▶️ python main.py"]) --> LOAD["📂 Load raw CSV<br/><code>load_data()</code>"]

    LOAD --> PHASE1{{"🧹 PHASE 1: Data Cleaning"}}

    PHASE1 --> DROP["Drop unused columns<br/><code>column_drop()</code>"]
    DROP --> RATE["Clean rating field<br/><code>clean_rate()</code>"]
    RATE --> COST["Clean cost field<br/><code>clean_approx_cost()</code>"]
    COST --> REST["Drop null rest_type<br/><code>clean_rest_type()</code>"]
    REST --> LOC["Drop null location<br/><code>clean_location()</code>"]
    LOC --> CUIS["Drop null cuisines<br/><code>clean_cuisines()</code>"]

    CUIS --> SAVE["💾 Save cleaned CSV<br/><code>data/cleaned_zomato.csv</code>"]

    SAVE --> PHASE2{{"📊 PHASE 2: Visualization"}}

    PHASE2 --> V1["📊 Top Locations Bar Chart"]
    PHASE2 --> V2["📊 Rating Distribution Histogram"]
    PHASE2 --> V3["📊 Online Order vs Rating"]
    PHASE2 --> V4["📊 Cost vs Rating Scatter"]
    PHASE2 --> V5["📊 Type vs Cost Bar Chart"]

    V1 --> IMG["🖼️ All PNGs saved to images/"]
    V2 --> IMG
    V3 --> IMG
    V4 --> IMG
    V5 --> IMG

    IMG --> DONE(["✅ Pipeline Complete"])

    style START fill:#00b894,stroke:#00cec9,color:#fff
    style PHASE1 fill:#0984e3,stroke:#74b9ff,color:#fff
    style PHASE2 fill:#e17055,stroke:#fab1a0,color:#fff
    style DONE fill:#00b894,stroke:#00cec9,color:#fff
    style SAVE fill:#a29bfe,stroke:#6c5ce7,color:#fff
    style IMG fill:#fd79a8,stroke:#e84393,color:#fff
```

---

### Data Cleaning Flow

A detailed view of every transformation applied to the raw data:

```mermaid
flowchart TD
    RAW["🗄️ Raw DataFrame<br/>~51K rows × 17 columns"] --> DROP

    subgraph STEP1 ["Step 1 · Column Removal"]
        DROP["column_drop()<br/>Remove: url, address,<br/>phone, dish_liked, menu_item"]
    end

    DROP -->|"~51K rows × 12 columns"| RATE

    subgraph STEP2 ["Step 2 · Rating Cleanup"]
        RATE["clean_rate()"]
        RATE --> R1["Replace 'NEW' → NaN"]
        R1 --> R2["Replace '-' → NaN"]
        R2 --> R3["Remove '/5' suffix"]
        R3 --> R4["Strip whitespace"]
        R4 --> R5["Drop rows where rate = NaN"]
        R5 --> R6["Cast to float"]
    end

    R6 --> COSTC

    subgraph STEP3 ["Step 3 · Cost Cleanup"]
        COSTC["clean_approx_cost()"]
        COSTC --> C1["Remove commas from cost strings"]
        C1 --> C2["Drop rows where cost = NaN"]
        C2 --> C3["Cast to float"]
    end

    C3 --> RESTC

    subgraph STEP4 ["Step 4 · Null Removal"]
        RESTC["clean_rest_type()<br/>Drop rows where rest_type = NaN"]
        RESTC --> LOCC["clean_location()<br/>Drop rows where location = NaN"]
        LOCC --> CUISC["clean_cuisines()<br/>Drop rows where cuisines = NaN"]
    end

    CUISC --> CLEAN["✅ Cleaned DataFrame<br/>~42K rows × 12 columns"]

    style RAW fill:#ff6b6b,stroke:#c0392b,color:#fff
    style CLEAN fill:#00b894,stroke:#00cec9,color:#fff
    style STEP1 fill:#dfe6e9,stroke:#636e72,color:#2d3436
    style STEP2 fill:#dfe6e9,stroke:#636e72,color:#2d3436
    style STEP3 fill:#dfe6e9,stroke:#636e72,color:#2d3436
    style STEP4 fill:#dfe6e9,stroke:#636e72,color:#2d3436
```

---

### Visualization Generation Flow

How each chart is produced from the cleaned DataFrame:

```mermaid
flowchart LR
    DF["🧹 Cleaned<br/>DataFrame"] --> V1 & V2 & V3 & V4 & V5

    subgraph Charts ["Generated Charts"]
        V1["top_locations_bar()<br/>──────────<br/>get_top_locations() →<br/>value_counts().head(10)<br/>──────────<br/>📊 Horizontal Bar"]

        V2["rating_distribution_histogram()<br/>──────────<br/>df['rate']<br/>bins=20<br/>──────────<br/>📊 Histogram"]

        V3["online_order_vs_rate_bar()<br/>──────────<br/>groupby('online_order')['rate'].mean()<br/>──────────<br/>📊 Bar + Annotations"]

        V4["cost_vs_rating_scatter()<br/>──────────<br/>cost vs rate<br/>alpha=0.3<br/>──────────<br/>📊 Scatter"]

        V5["type_vs_cost_barh()<br/>──────────<br/>groupby('listed_in(type)')['cost'].mean()<br/>──────────<br/>📊 Horizontal Bar"]
    end

    V1 --> O1["🖼️ top_locations.png"]
    V2 --> O2["🖼️ rating_distributions.png"]
    V3 --> O3["🖼️ online_order_vs_rate.png"]
    V4 --> O4["🖼️ cost_vs_rating.png"]
    V5 --> O5["🖼️ type_vs_cost.png"]

    style DF fill:#0984e3,stroke:#74b9ff,color:#fff
    style Charts fill:#ffeaa7,stroke:#fdcb6e,color:#2d3436
```

---

## 📦 Dataset Details

### Raw Dataset Schema

The original `zomato.csv` contains **~51,717 rows** and **17 columns**:

| # | Column | Type | Description | Example |
|---|--------|------|-------------|---------|
| 1 | `url` | string | Zomato page URL | `https://www.zomato.com/bangalore/...` |
| 2 | `address` | string | Full street address | `942, 21st Main Road, Banashankari` |
| 3 | `name` | string | Restaurant name | `Jalsa` |
| 4 | `online_order` | string | Accepts online orders? | `Yes` / `No` |
| 5 | `book_table` | string | Table booking available? | `Yes` / `No` |
| 6 | `rate` | string | Rating out of 5 (raw) | `4.1/5`, `NEW`, `-` |
| 7 | `votes` | int | Number of votes | `775` |
| 8 | `phone` | string | Contact number | `080 42297555` |
| 9 | `location` | string | Neighborhood / locality | `Banashankari` |
| 10 | `rest_type` | string | Type of restaurant | `Casual Dining` |
| 11 | `dish_liked` | string | Popular dishes | `Pasta, Biryani` |
| 12 | `cuisines` | string | Cuisine types served | `North Indian, Chinese` |
| 13 | `approx_cost(for two people)` | string | Cost for two (raw) | `800`, `1,200` |
| 14 | `reviews_list` | string | User reviews (JSON-like) | `[('Rated 4.0', 'FLAVOUR...')]` |
| 15 | `menu_item` | string | Menu items | `[]` |
| 16 | `listed_in(type)` | string | Listing category | `Buffet`, `Delivery` |
| 17 | `listed_in(city)` | string | Listed city area | `Banashankari` |

### Columns Dropped During Cleaning

The following 5 columns are dropped by `column_drop()` as they are not needed for analysis:

```
❌ url            — Web link, not useful for analytics
❌ address         — Free text, redundant with 'location'
❌ phone           — Contact info, not relevant
❌ dish_liked      — Sparse and inconsistent
❌ menu_item       — Mostly empty lists
```

### Cleaned Dataset Schema

After cleaning, the dataset retains **12 columns** with all values properly typed:

| Column | Final Type | Notes |
|--------|-----------|-------|
| `name` | string | Restaurant name |
| `online_order` | string | `Yes` / `No` |
| `book_table` | string | `Yes` / `No` |
| `rate` | **float** | Numeric rating (e.g., `4.1`) — parsed from `"4.1/5"` |
| `votes` | int | Number of customer votes |
| `location` | string | Neighborhood name — no nulls |
| `rest_type` | string | Restaurant type — no nulls |
| `cuisines` | string | Cuisine list — no nulls |
| `approx_cost(for two people)` | **float** | Numeric cost — commas removed, parsed |
| `reviews_list` | string | Raw review text |
| `listed_in(type)` | string | Listing category |
| `listed_in(city)` | string | City area |

---

## 🚀 Getting Started

### Prerequisites

| Requirement | Version |
|-------------|---------|
| Python | 3.8+ |
| pip | Latest |

### Installation

1. **Clone the repository:**

    ```bash
    git clone <repository-url>
    cd project_2
    ```

2. **Create and activate a virtual environment** (recommended):

    ```bash
    python3 -m venv venv
    source venv/bin/activate        # macOS/Linux
    # venv\Scripts\activate          # Windows
    ```

3. **Install dependencies:**

    ```bash
    pip install pandas numpy matplotlib
    ```

    Or if a `requirements.txt` is available:

    ```bash
    pip install -r requirements.txt
    ```

### Running the Pipeline

```bash
python main.py
```

**Expected behavior:**

1. Loads `zomato.csv` (may take a few seconds due to file size ~574 MB)
2. Applies all cleaning transformations sequentially
3. Saves `data/cleaned_zomato.csv` to disk
4. Generates 5 charts and saves them to `images/`
5. Displays each chart interactively via `plt.show()`

> **💡 Tip:** If running on a headless server (no display), set the Matplotlib backend before running:
> ```bash
> MPLBACKEND=Agg python main.py
> ```

---

## 📘 Module Reference

### `main.py` — Orchestrator

The entry point that wires together cleaning and visualization. It follows a strict sequential order:

```python
def main():
    # Phase 1: Load & Clean
    df = load_data()
    df = column_drop(df)
    df = clean_rate(df)
    df = clean_approx_cost(df)
    df = clean_rest_type(df)
    df = clean_location(df)
    df = clean_cuisines(df)
    df.to_csv("data/cleaned_zomato.csv", index=False)

    # Phase 2: Visualize
    top_locations_bar(df)
    rating_distribution_histogram(df)
    online_order_vs_rate_bar(df)
    cost_vs_rating_scatter(df)
    type_vs_cost_barh(df)
```

> ⚠️ **Order matters**: Each cleaning function may drop rows, so subsequent functions operate on progressively smaller DataFrames.

---

### `cleaning.py` — Data Cleaning Engine

| Function | Purpose | Key Operations |
|----------|---------|----------------|
| `load_data()` | Load raw CSV into DataFrame | `pd.read_csv("zomato.csv")` |
| `column_drop(df)` | Remove irrelevant columns | Drops `url`, `address`, `phone`, `dish_liked`, `menu_item` |
| `clean_rate(df)` | Parse and normalize ratings | Replace `"NEW"`/`"-"` → NaN, remove `"/5"`, strip whitespace, cast to `float` |
| `clean_approx_cost(df)` | Parse cost field | Remove commas, drop NaN, cast to `float` |
| `clean_rest_type(df)` | Remove null restaurant types | `dropna(subset=["rest_type"])` |
| `clean_location(df)` | Remove null locations | `dropna(subset=["location"])` |
| `clean_cuisines(df)` | Remove null cuisines | `dropna(subset=["cuisines"])` |
| `get_top_locations(df)` | Get top 10 locations by count | `value_counts().head(10)` — used by visualization |
| `online_order_vs_rate(df)` | Get mean rating by online order | `groupby("online_order")["rate"].mean()` — used by visualization |

---

### `visualization.py` — Chart Generation Engine

| Function | Chart Type | X-Axis | Y-Axis | Saved To |
|----------|-----------|--------|--------|----------|
| `top_locations_bar(df)` | Horizontal Bar | Restaurant Count | Location Name | `images/top_locations.png` |
| `rating_distribution_histogram(df)` | Histogram (20 bins) | Rating | Frequency | `images/rating_distributions.png` |
| `online_order_vs_rate_bar(df)` | Bar + Value Labels | Online Order (Yes/No) | Mean Rating | `images/online_order_vs_rate.png` |
| `cost_vs_rating_scatter(df)` | Scatter (α=0.3) | Approx Cost | Rating | `images/cost_vs_rating.png` |
| `type_vs_cost_barh(df)` | Horizontal Bar | Mean Cost | Restaurant Type | `images/type_vs_cost.png` |

---

## 📊 Visualizations Generated

### 1. Top 10 Locations with Most Restaurants
> **File:** `images/top_locations.png`
>
> Shows which Bangalore neighborhoods have the highest concentration of listed restaurants. Useful for understanding restaurant market saturation.

### 2. Distribution of Restaurant Ratings
> **File:** `images/rating_distributions.png`
>
> A 20-bin histogram revealing the spread and central tendency of restaurant ratings. Most ratings cluster in the 3.5–4.2 range.

### 3. Mean Rating by Online Order Availability
> **File:** `images/online_order_vs_rate.png`
>
> Compares the average rating of restaurants that accept online orders vs. those that don't. Annotated with exact mean values on each bar.

### 4. Cost vs. Rating Scatter Plot
> **File:** `images/cost_vs_rating.png`
>
> Explores whether higher-priced restaurants tend to receive better ratings. Uses transparency (α=0.3) to handle overplotting.

### 5. Restaurant Type vs. Average Cost
> **File:** `images/type_vs_cost.png`
>
> Compares average meal cost across different restaurant categories (Buffet, Delivery, Dine-out, etc.).

---

## 🔬 Data Cleaning Methodology

The cleaning pipeline addresses several real-world data quality issues found in the raw Zomato dataset:

### Problem → Solution Mapping

```mermaid
flowchart LR
    subgraph Problems ["🔴 Data Quality Issues"]
        P1["Irrelevant columns<br/>(url, phone, etc.)"]
        P2["Ratings as strings<br/>('4.1/5', 'NEW', '-')"]
        P3["Costs with commas<br/>('1,200')"]
        P4["Missing values in<br/>key analysis columns"]
    end

    subgraph Solutions ["🟢 Applied Solutions"]
        S1["Drop 5 columns<br/>via column_drop()"]
        S2["Regex + type casting<br/>via clean_rate()"]
        S3["String replace + cast<br/>via clean_approx_cost()"]
        S4["dropna() on rest_type,<br/>location, cuisines"]
    end

    P1 --> S1
    P2 --> S2
    P3 --> S3
    P4 --> S4

    style Problems fill:#ff7675,stroke:#d63031,color:#fff
    style Solutions fill:#00b894,stroke:#00cec9,color:#fff
```

### Row Reduction Summary

| Stage | Approx Rows | Rows Removed |
|-------|------------|--------------|
| Raw data loaded | ~51,717 | — |
| After `column_drop()` | ~51,717 | 0 (columns only) |
| After `clean_rate()` | ~46,000 | ~5,700 |
| After `clean_approx_cost()` | ~45,800 | ~200 |
| After `clean_rest_type()` | ~45,700 | ~100 |
| After `clean_location()` | ~45,700 | ~0 |
| After `clean_cuisines()` | ~45,600 | ~100 |

> **Note:** Exact numbers depend on the dataset version. Approximately **12%** of rows are dropped during cleaning.

---

## 🗺️ Future Roadmap

- [ ] **Duplicate Detection** — Identify and remove duplicate restaurant entries based on name + location
- [ ] **Cuisine Normalization** — Standardize cuisine labels (e.g., `"North Indian"` vs `"north indian"`)
- [ ] **Unit Tests** — Add pytest-based tests for all cleaning functions with edge cases
- [ ] **requirements.txt** — Pin exact dependency versions for reproducibility
- [ ] **Interactive Dashboards** — Replace static PNGs with Plotly/Dash interactive visualizations
- [ ] **Sentiment Analysis** — Analyze the `reviews_list` column for customer sentiment
- [ ] **Geographic Mapping** — Plot restaurant density on an actual Bangalore map using Folium
- [ ] **CLI Arguments** — Accept input/output paths and chart selection via `argparse`
- [ ] **Logging** — Replace print statements with Python's `logging` module
- [ ] **Docker Support** — Containerize the pipeline for environment-agnostic execution

---

## 🤝 Contributing

Contributions are welcome! To get started:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

Please ensure your code follows PEP 8 conventions and includes docstrings for any new functions.

---

## 📄 License

This project is provided for **educational and analysis purposes**. The Zomato dataset is publicly available and used here under fair use for data science learning.

---

<div align="center">
    <sub>Built with ❤️ using Python, Pandas, and Matplotlib</sub>
</div>
