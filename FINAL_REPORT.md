# Cognifyz Data Analysis Internship Project

**Student Name:** Sujithkumar M
**Internship Domain:** Data Analysis
**Levels Completed:** Level 1 (all 4 tasks) and Level 2 (all 4 tasks)

---

## 1. Introduction

This report presents the complete analysis performed for the Cognifyz Data Analysis
Internship. Per the official task document, any 2 of the 3 available levels could be
selected; this project completes **Level 1 (4 tasks)** and **Level 2 (4 tasks)**, for a
total of **8 tasks**. Level 3 was not attempted.

All results in this report are calculated directly from the official `Dataset.csv` file
using Python (pandas, NumPy, Matplotlib, and Seaborn). No values, statistics, or findings
are invented — every number here is reproduced exactly in `analysis.ipynb`, `analysis.py`,
and the CSV files in `results/`.

## 2. Internship Task Overview

| Level | Task | Description |
|---|---|---|
| Level 1 | Task 1 | Top Cuisines |
| Level 1 | Task 2 | City Analysis |
| Level 1 | Task 3 | Price Range Distribution |
| Level 1 | Task 4 | Online Delivery |
| Level 2 | Task 1 | Restaurant Ratings |
| Level 2 | Task 2 | Cuisine Combination |
| Level 2 | Task 3 | Geographic Analysis |
| Level 2 | Task 4 | Restaurant Chains |

## 3. Dataset Overview

- **File:** `Dataset.csv`
- **Shape:** 9,551 rows x 21 columns
- **Duplicate rows:** 0
- **Missing values:** Only the `Cuisines` column has missing values (9 rows)
- **Key columns used:** `Restaurant Name`, `City`, `Cuisines`, `Price range`,
  `Aggregate rating`, `Votes`, `Has Online delivery`, `Latitude`, `Longitude`

## 4. Data Preparation

The original `Dataset.csv` was never modified. Cleaning and filtering were applied only
locally, within the specific task that required it:

- **Cuisine counting (Task L1-T1, L2-T2):** the 9 rows with missing `Cuisines` were
  excluded only from cuisine counting.
- **Ratings (Task L2-T1):** a rating of `0` was confirmed (via `Rating text = "Not Rated"`)
  to represent unrated restaurants, not a genuinely low score. These rows were kept in the
  overall distribution as their own category, with an additional rated-only view provided.
- **Geographic analysis (Task L2-T3):** rows with missing, `(0, 0)`, or out-of-range
  coordinates (497 rows) were excluded only from the map/scatter plot and city-coordinate
  summary.

---

# 5. LEVEL 1

## Task 1: Top Cuisines

**Objective:** Determine the top three most common cuisines and the percentage of
restaurants serving each.

**Methodology:** Each restaurant's `Cuisines` value was split on commas, trimmed, and each
individual cuisine counted separately, so a restaurant serving "North Indian, Chinese"
counts once for each cuisine. A small number of rows list the same cuisine twice by mistake
(e.g. "Mughlai, Mughlai"); these are counted only once per restaurant.

**Results:**

| Cuisine | Restaurant Count | Percentage of Restaurants (%) |
|---|---|---|
| North Indian | 3,960 | 41.46 |
| Chinese | 2,733 | 28.61 |
| Fast Food | 1,986 | 20.79 |

![Top Cuisines](charts/level1_task1_top_cuisines.png)

**Key Findings:** North Indian, Chinese, and Fast Food are the three most common cuisines.
Because restaurants can serve multiple cuisines, the percentages do not sum to 100%.

**Interpretation:** North Indian cuisine's dominance is closely tied to the large number of
restaurants located in Indian cities, especially New Delhi, as shown in Task 2.

## Task 2: City Analysis

**Objective:** Identify the city with the most restaurants, calculate average ratings per
city, and find the city with the highest average rating.

**Results:**

- City with the highest number of restaurants: **New Delhi** (5,473 restaurants)
- City with the highest average rating: **Inner City** (average rating 4.9)

| City | Restaurant Count | Average Rating |
|---|---|---|
| New Delhi | 5,473 | 2.44 |
| Gurgaon | 1,118 | 2.65 |
| Noida | 1,080 | 2.04 |
| Faridabad | 251 | 1.87 |
| Ghaziabad | 25 | 2.85 |

![City Analysis](charts/level1_task2_city_analysis.png)

**Key Findings:** New Delhi overwhelmingly leads in restaurant count. The city with the
single highest average rating, Inner City, has only **2 restaurants** in the dataset (both
rated 4.9).

**Small-Sample Limitation:** This result is reported as the official answer, but a 2-
restaurant average is not statistically comparable to New Delhi's average, which is based
on thousands of restaurants. No artificial minimum-restaurant threshold was applied, per
the task instructions, but this limitation is explicitly noted here.

## Task 3: Price Range Distribution

**Objective:** Visualize the distribution of price ranges and calculate the percentage of
restaurants in each.

**Results:**

| Price Range | Restaurant Count | Percentage (%) |
|---|---|---|
| 1 (Lowest) | 4,444 | 46.53 |
| 2 | 3,113 | 32.59 |
| 3 | 1,408 | 14.74 |
| 4 (Highest) | 586 | 6.14 |

![Price Range Distribution](charts/level1_task3_price_range.png)

**Key Findings:** Price range 1 is the most common (46.53% of restaurants), and price range
4 is the least common (6.14%). Ranges 1 and 2 together account for roughly 79% of all
restaurants.

**Interpretation:** The dataset skews heavily toward affordable dining options, with
premium-priced restaurants being comparatively rare.

## Task 4: Online Delivery

**Objective:** Determine the percentage of restaurants offering online delivery and compare
average ratings with and without it.

**Results:**

| Online Delivery | Restaurant Count | Percentage (%) | Average Rating |
|---|---|---|---|
| Yes | 2,451 | 25.66 | 3.25 |
| No | 7,100 | 74.34 | 2.47 |

![Online Delivery](charts/level1_task4_online_delivery.png)

**Key Findings:** About a quarter of restaurants (25.66%) offer online delivery.
Restaurants that do have a noticeably higher average rating (3.25) than those that do not
(2.47).

**Interpretation:** This is an observed association, not a causal relationship — other
factors (city, price range, cuisine) may also influence both the availability of delivery
and the average rating.

---

# 6. LEVEL 2

## Task 1: Restaurant Ratings

**Objective:** Analyze the distribution of aggregate ratings, determine the most common
rating range, and calculate the average number of votes per restaurant.

**Rating 0 Investigation:** All restaurants with `Aggregate rating == 0` have
`Rating text == "Not Rated"` — confirming that 0 represents an unrated restaurant, not a
genuinely poor score. There are 2,148 such restaurants (22.49% of the dataset). These were
kept in the distribution as their own category.

**Results:**

| Rating Range | Restaurant Count | Percentage (%) |
|---|---|---|
| 0 (Not Rated) | 2,148 | 22.49 |
| 0.1-1.0 | 0 | 0.00 |
| 1.1-2.0 | 10 | 0.10 |
| 2.1-3.0 | 1,891 | 19.80 |
| 3.1-3.5 | 2,502 | 26.20 |
| 3.6-4.0 | 1,886 | 19.75 |
| 4.1-4.5 | 908 | 9.51 |
| 4.6-5.0 | 206 | 2.16 |

- Most common rating range among **rated** restaurants: **3.1-3.5** (2,502 restaurants, 26.20%)
- Average votes per restaurant (all restaurants): **156.91**
- Average votes per restaurant (rated restaurants only): **202.19**

![Rating Distribution](charts/level2_task1_rating_distribution.png)

**Key Findings:** Ratings are concentrated in the "Average to Very Good" range (2.1-4.0).
Roughly 1 in 5 restaurants has not yet received a rating, and unrated restaurants also tend
to have far fewer votes, which pulls down the overall average vote count.

## Task 2: Cuisine Combination

**Objective:** Identify the most common cuisine combinations and check whether certain
combinations tend to have higher ratings.

**Methodology:** Each complete, unsplit `Cuisines` string (e.g. "North Indian, Mughlai,
Chinese") is treated as one combination — distinct from Task L1-T1, where cuisines were
split and counted individually.

**Most Common Combinations:**

| Cuisine Combination | Restaurant Count | Average Rating |
|---|---|---|
| North Indian | 936 | 1.67 |
| North Indian, Chinese | 511 | 2.42 |
| Fast Food | 354 | 2.12 |
| Chinese | 354 | 2.04 |
| North Indian, Mughlai | 334 | 2.89 |
| Cafe | 299 | 2.89 |
| Bakery | 218 | 1.92 |
| North Indian, Mughlai, Chinese | 197 | 2.57 |

**Reliable comparison (minimum 10 restaurants per combination):** Among combinations with
at least 10 restaurants, several multi-cuisine combinations achieve noticeably higher
average ratings than common single-cuisine listings such as plain "North Indian" (1.67) or
plain "Chinese" (2.04). The full ranked table is available in
`results/cuisine_combinations.csv`.

![Cuisine Combinations](charts/level2_task2_cuisine_combinations.png)

**Key Findings:** Single-cuisine restaurants dominate the most-common list, but well-
supported multi-cuisine combinations tend to have somewhat higher average ratings.

**Assumptions/Limitations:** Combinations backed by only 1 restaurant were excluded from
the reliable comparison, since a single data point cannot support a general conclusion
about that combination's quality.

## Task 3: Geographic Analysis

**Objective:** Plot restaurant locations using longitude/latitude and identify visible
geographic patterns or concentrations.

**Data Validation:** 497 rows had missing, `(0, 0)`, or out-of-range coordinates and were
excluded from the plot and geographic summary; 9,054 rows had valid coordinates.

![Geographic Analysis](charts/level2_task3_geographic_analysis.png)

**Top Cities by Restaurant Count (valid coordinates):**

| City | Restaurant Count | Average Latitude | Average Longitude |
|---|---|---|---|
| New Delhi | 5,240 | 28.6165 | 77.1900 |
| Gurgaon | 1,070 | 28.4669 | 77.0715 |
| Noida | 987 | 28.5668 | 77.2820 |
| Faridabad | 229 | 28.4333 | 77.3117 |
| Ghaziabad | 25 | 28.6375 | 77.3625 |

**Key Findings:** The scatter plot shows a very dense concentration of restaurants around
77°E, 28°N — the Delhi-NCR region of India (New Delhi, Gurgaon, Noida, Faridabad,
Ghaziabad) — consistent with the city restaurant counts from Task L1-T2. Smaller, more
dispersed clusters appear elsewhere globally (e.g. the United States, United Arab Emirates,
and parts of Oceania), each with far fewer restaurants than the Delhi-NCR concentration.

**Interpretation:** These are visual/descriptive concentrations identified from coordinate
density and city counts. No formal clustering algorithm (such as k-means or DBSCAN) was
applied, so this is not presented as machine-learning-based clustering.

## Task 4: Restaurant Chains

**Objective:** Identify restaurant chains in the dataset and analyze their ratings and
popularity.

**Assumption:** The dataset has no dedicated chain-identifier column. As an operational
definition, any `Restaurant Name` repeated more than once is treated as a potential chain.
This is a reasonable but unverified proxy — repeated names are not confirmed to be the same
corporate brand in every case.

**Results — Repeated Brands with the Most Outlets:**

| Restaurant Name | Outlet Count | Average Rating | Total Votes | Average Votes per Outlet |
|---|---|---|---|---|
| Cafe Coffee Day | 83 | 2.42 | 2,428 | 29.25 |
| Domino's Pizza | 79 | 2.74 | 6,643 | 84.09 |
| Subway | 63 | 2.91 | 6,124 | 97.21 |
| Green Chick Chop | 51 | 2.67 | 964 | 18.90 |
| McDonald's | 48 | 3.34 | 5,291 | 110.23 |
| Keventers | 34 | 2.87 | 1,263 | 37.15 |
| Pizza Hut | 30 | 3.32 | 4,961 | 165.37 |
| Giani | 29 | 2.69 | 854 | 29.45 |
| Baskin Robbins | 28 | 1.86 | 428 | 15.29 |
| Barbeque Nation | 26 | 4.35 | 28,142 | 1,082.38 |

![Restaurant Chains](charts/level2_task4_restaurant_chains.png)

**Key Findings:** Cafe Coffee Day has the most outlets (83), followed by Domino's Pizza
(79) and Subway (63). Barbeque Nation stands out with a very high average rating (4.35) and
by far the highest total votes (28,142) among repeated brands, despite a moderate outlet
count (26) — indicating exceptional per-outlet popularity rather than sheer scale.

**Interpretation:** Outlet count reflects market presence, while votes act as a proxy for
popularity; the two do not always move together. Full results for all repeated brands are
in `results/restaurant_chains.csv`.

---

## 7. Overall Key Findings

1. North Indian, Chinese, and Fast Food are the most common cuisines, with North Indian
   present in about 41% of restaurants.
2. New Delhi dominates the dataset by restaurant count; small-sample cities like Inner City
   can show misleadingly high average ratings.
3. Nearly half of restaurants fall in the lowest price range, showing an affordability skew.
4. Restaurants offering online delivery have a meaningfully higher average rating, though
   this is only an association.
5. About 22% of restaurants are unrated; among rated restaurants, 3.1-3.5 is the most
   common range.
6. Well-supported multi-cuisine combinations tend to rate higher than common single-cuisine
   listings.
7. Restaurant density is heavily concentrated in the Delhi-NCR region of India.
8. Cafe Coffee Day, Domino's Pizza, and Subway have the most outlets among repeated
   restaurant names; Barbeque Nation stands out for exceptional popularity per outlet.

## 8. Assumptions

- A restaurant is treated as part of a "chain" if its exact name is repeated in the
  dataset, since no dedicated chain-ID column exists.
- Cuisine combinations in Level 2 Task 2 are treated as complete, unsplit strings, distinct
  from the split-and-count approach in Level 1 Task 1.
- Minimum sample thresholds (10 restaurants for cuisine combinations, 5 outlets for chains)
  were applied only for comparisons intended to be statistically reliable; raw rankings are
  also shown separately.

## 9. Limitations

- The dataset has no timestamp column, so trends over time could not be analyzed.
- Some cities and cuisine combinations are represented by very few restaurants, making
  their averages statistically fragile (explicitly flagged where relevant).
- Repeated restaurant names are an approximation for "chains" and may not perfectly reflect
  true corporate ownership.
- No formal clustering algorithm was applied in the geographic analysis; concentrations are
  described from visual inspection and city-level counts, not a machine-learning model.

## 10. Conclusion

This project completed all 8 required tasks across Level 1 and Level 2 of the Cognifyz Data
Analysis Internship, using only the official `Dataset.csv`. Every statistic, table, and
chart in this report was computed directly from the dataset and is reproducible via
`analysis.py` and `analysis.ipynb`. The analysis reveals a dataset heavily weighted toward
Indian restaurants (especially in the Delhi-NCR region), with clear patterns around
cuisine popularity, pricing, online delivery, and restaurant chain presence, while also
highlighting where sample sizes are too small to draw strong conclusions.
