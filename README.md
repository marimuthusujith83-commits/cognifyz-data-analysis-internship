# Cognifyz Data Analysis Internship Project

**Student Name:** Sujithkumar M
**Internship Domain:** Data Analysis

## Project Overview

This project is a complete submission for the Cognifyz Technologies Data Analysis
Internship. It covers **Level 1** and **Level 2** of the official task list (any 2 of the 3
available levels), for a total of **8 completed tasks**. Level 3 was not attempted.

All analysis is performed on the official `Dataset.csv` restaurant dataset using Python.
Every result, chart, and finding in this project is calculated directly from the dataset —
nothing is fabricated or hard-coded.

## Dataset Overview

- **File:** `Dataset.csv`
- **Rows:** 9,551 restaurants
- **Columns:** 21
- **Key fields:** Restaurant Name, City, Cuisines, Price range, Aggregate rating, Votes,
  Has Online delivery, Latitude, Longitude

## Tools and Technologies

- Python 3
- pandas, NumPy — data manipulation
- Matplotlib, Seaborn — visualization
- Jupyter Notebook — analysis and reporting

## Selected Levels

- ✅ Level 1 — All 4 tasks
- ✅ Level 2 — All 4 tasks
- ❌ Level 3 — Not attempted (per project scope)

## All 8 Tasks Completed

**Level 1**
1. Top Cuisines
2. City Analysis
3. Price Range Distribution
4. Online Delivery

**Level 2**
1. Restaurant Ratings
2. Cuisine Combination
3. Geographic Analysis
4. Restaurant Chains

## Project Structure

```
Cognifyz_Data_Analysis_Internship_Sujithkumar_M/
├── Dataset.csv                     # Original dataset
├── README.md                       # This file
├── requirements.txt                # Python dependencies
├── analysis.ipynb                  # Main notebook with executed outputs (all 8 tasks)
├── analysis.py                     # Reproducible script version of the full analysis
├── FINAL_REPORT.md                 # Full written report (all 8 tasks)
├── FINAL_REPORT.pdf                # PDF version of the report
├── Level_1/                        # Per-task folders (charts + notes) for Level 1
│   ├── Task_1_Top_Cuisines/
│   ├── Task_2_City_Analysis/
│   ├── Task_3_Price_Range_Distribution/
│   └── Task_4_Online_Delivery/
├── Level_2/                        # Per-task folders (charts + notes) for Level 2
│   ├── Task_1_Restaurant_Ratings/
│   ├── Task_2_Cuisine_Combination/
│   ├── Task_3_Geographic_Analysis/
│   └── Task_4_Restaurant_Chains/
├── charts/                         # All 8 required PNG charts
└── results/                        # All 8 required result CSV files
```

## Installation Instructions

1. Ensure Python 3.9+ is installed.
2. From the project root, install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run the Project

**Option A — Run the script (fastest, regenerates all charts and CSVs):**
```bash
python analysis.py
```

**Option B — Run the notebook (recommended for reviewing the full analysis):**
```bash
jupyter notebook analysis.ipynb
```
Then run all cells (`Kernel > Restart & Run All`) to reproduce every output from scratch.

Both approaches read only from `Dataset.csv` and write charts to `charts/` and result
tables to `results/`.

## Key Findings

- **Top cuisines:** North Indian (41.46%), Chinese (28.61%), and Fast Food (20.79%) are the
  three most common cuisines.
- **Cities:** New Delhi has by far the most restaurants (5,473); the numerically highest
  average-rated city, Inner City, has only 2 restaurants — a small-sample result.
- **Price range:** 46.53% of restaurants are in the lowest price range; only 6.14% are in
  the highest.
- **Online delivery:** 25.66% of restaurants offer online delivery, and these restaurants
  have a higher average rating (3.25) than those without (2.47).
- **Ratings:** 22.49% of restaurants are unrated; among rated restaurants, 3.1-3.5 is the
  most common rating range.
- **Cuisine combinations:** Well-supported multi-cuisine combinations tend to have higher
  average ratings than common single-cuisine listings.
- **Geography:** Restaurant density is heavily concentrated in the Delhi-NCR region of
  India.
- **Restaurant chains:** Cafe Coffee Day (83 outlets), Domino's Pizza (79), and Subway (63)
  have the most outlets among repeated restaurant names; Barbeque Nation stands out with
  the highest total votes and a 4.35 average rating.

Full details, tables, and charts for every task are in `FINAL_REPORT.md` / `FINAL_REPORT.pdf`
and `analysis.ipynb`.

## Assumptions

- A restaurant name repeated more than once in the dataset is treated as an operational
  proxy for a "restaurant chain," since no dedicated chain-ID column exists.
- Cuisine combinations in Level 2 Task 2 are treated as complete, unsplit strings, distinct
  from the individually-split cuisine counting used in Level 1 Task 1.
- Minimum sample thresholds (10 restaurants for cuisine combinations, 5 outlets for chains)
  were applied for comparisons intended to be statistically reliable.

## Limitations

- No timestamp column exists, so trends over time could not be analyzed.
- Some cities and cuisine combinations have very few restaurants, making their averages
  statistically fragile.
- Repeated restaurant names are an approximation for chains and may not always reflect true
  corporate ownership.
- Geographic concentrations are identified visually and via city-level counts, not through
  a formal clustering algorithm.

## Conclusion

This project delivers a complete, reproducible, and transparent analysis of the Cognifyz
restaurant dataset across all 8 required tasks in Level 1 and Level 2, supported by actual
executed code, result tables, and charts generated entirely from `Dataset.csv`.
