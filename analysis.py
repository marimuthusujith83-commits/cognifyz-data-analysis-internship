"""
Cognifyz Data Analysis Internship Project
Student: Sujithkumar M
Levels Completed: Level 1 (all 4 tasks) and Level 2 (all 4 tasks)

This script performs the complete, reproducible analysis of Dataset.csv.
Run with:  python analysis.py
It regenerates every chart (charts/) and every result table (results/).
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")
plt.rcParams["figure.dpi"] = 110

CHARTS = "charts"
RESULTS = "results"

# ---------------------------------------------------------------------------
# 0. DATASET AUDIT
# ---------------------------------------------------------------------------

def load_and_audit(path="Dataset.csv"):
    df = pd.read_csv(path)

    print("=" * 70)
    print("DATASET AUDIT")
    print("=" * 70)
    print(f"Shape: {df.shape[0]} rows x {df.shape[1]} columns")
    print("\nColumn names:")
    print(list(df.columns))
    print("\nFirst 5 rows:")
    print(df.head())
    print("\nData types:")
    print(df.dtypes)
    print("\nMissing values by column:")
    print(df.isnull().sum()[df.isnull().sum() > 0])
    print("\nDuplicate rows:", df.duplicated().sum())
    print("\nDescriptive statistics (numeric columns):")
    print(df.describe())

    return df


# ---------------------------------------------------------------------------
# LEVEL 1 - TASK 1: TOP CUISINES
# ---------------------------------------------------------------------------

def level1_task1_top_cuisines(df):
    cuisine_series = df["Cuisines"].dropna()
    total_restaurants = len(df)

    all_cuisines = []
    for entry in cuisine_series:
        # Use a set so a restaurant is only counted once per cuisine even if the
        # same cuisine is accidentally listed twice in its Cuisines field
        # (this happens for a handful of rows in the raw dataset, e.g. "Mughlai, Mughlai").
        parts = set(c.strip() for c in entry.split(","))
        all_cuisines.extend(parts)

    cuisine_counts = pd.Series(all_cuisines).value_counts()
    top3 = cuisine_counts.head(3)

    result = pd.DataFrame({
        "Cuisine": cuisine_counts.index,
        "Restaurant Count": cuisine_counts.values,
    })
    result["Percentage of Restaurants (%)"] = (
        result["Restaurant Count"] / total_restaurants * 100
    ).round(2)

    result_top3 = result.head(3).reset_index(drop=True)
    result.to_csv(f"{RESULTS}/top_cuisines.csv", index=False)

    # Chart: top 10 cuisines for a fuller, still-readable picture, top 3 highlighted
    top10 = result.head(10)
    colors = ["#d62728" if i < 3 else "#4c72b0" for i in range(len(top10))]
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(top10["Cuisine"], top10["Restaurant Count"], color=colors)
    ax.set_title("Top 10 Cuisines by Number of Restaurants\n(Top 3 highlighted in red)", fontsize=13)
    ax.set_xlabel("Cuisine")
    ax.set_ylabel("Number of Restaurants")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(f"{CHARTS}/level1_task1_top_cuisines.png")
    plt.close()

    return result_top3, result


# ---------------------------------------------------------------------------
# LEVEL 1 - TASK 2: CITY ANALYSIS
# ---------------------------------------------------------------------------

def level1_task2_city_analysis(df):
    city_counts = df["City"].value_counts()
    city_avg_rating = df.groupby("City")["Aggregate rating"].mean().round(2)

    city_summary = pd.DataFrame({
        "City": city_counts.index,
        "Restaurant Count": city_counts.values,
    })
    city_summary["Average Rating"] = city_summary["City"].map(city_avg_rating).round(2)
    city_summary = city_summary.sort_values("Restaurant Count", ascending=False).reset_index(drop=True)
    city_summary.to_csv(f"{RESULTS}/city_analysis.csv", index=False)

    top_city_by_count = city_summary.iloc[0]
    top_city_by_rating_row = city_summary.sort_values("Average Rating", ascending=False).iloc[0]

    top15 = city_summary.head(15)
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.bar(top15["City"], top15["Restaurant Count"], color="#4c72b0")
    ax.set_title("Top 15 Cities by Number of Restaurants", fontsize=13)
    ax.set_xlabel("City")
    ax.set_ylabel("Number of Restaurants")
    plt.xticks(rotation=60, ha="right")
    plt.tight_layout()
    plt.savefig(f"{CHARTS}/level1_task2_city_analysis.png")
    plt.close()

    return city_summary, top_city_by_count, top_city_by_rating_row


# ---------------------------------------------------------------------------
# LEVEL 1 - TASK 3: PRICE RANGE DISTRIBUTION
# ---------------------------------------------------------------------------

def level1_task3_price_range(df):
    total = len(df)
    price_counts = df["Price range"].value_counts().sort_index()
    price_summary = pd.DataFrame({
        "Price Range": price_counts.index,
        "Restaurant Count": price_counts.values,
    })
    price_summary["Percentage (%)"] = (price_summary["Restaurant Count"] / total * 100).round(2)
    price_summary.to_csv(f"{RESULTS}/price_range_distribution.csv", index=False)

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.bar(price_summary["Price Range"].astype(str), price_summary["Restaurant Count"],
           color=["#55a868", "#4c72b0", "#dd8452", "#c44e52"])
    ax.set_title("Distribution of Restaurants by Price Range", fontsize=13)
    ax.set_xlabel("Price Range (1 = Lowest, 4 = Highest)")
    ax.set_ylabel("Number of Restaurants")
    plt.tight_layout()
    plt.savefig(f"{CHARTS}/level1_task3_price_range.png")
    plt.close()

    return price_summary


# ---------------------------------------------------------------------------
# LEVEL 1 - TASK 4: ONLINE DELIVERY
# ---------------------------------------------------------------------------

def level1_task4_online_delivery(df):
    total = len(df)
    counts = df["Has Online delivery"].value_counts()
    yes_count = int(counts.get("Yes", 0))
    no_count = int(counts.get("No", 0))
    yes_pct = round(yes_count / total * 100, 2)
    no_pct = round(no_count / total * 100, 2)

    avg_rating_yes = round(df[df["Has Online delivery"] == "Yes"]["Aggregate rating"].mean(), 2)
    avg_rating_no = round(df[df["Has Online delivery"] == "No"]["Aggregate rating"].mean(), 2)

    summary = pd.DataFrame({
        "Online Delivery": ["Yes", "No"],
        "Restaurant Count": [yes_count, no_count],
        "Percentage (%)": [yes_pct, no_pct],
        "Average Rating": [avg_rating_yes, avg_rating_no],
    })
    summary.to_csv(f"{RESULTS}/online_delivery_analysis.csv", index=False)

    fig, axes = plt.subplots(1, 2, figsize=(11, 5))
    axes[0].bar(summary["Online Delivery"], summary["Restaurant Count"], color=["#4c72b0", "#c44e52"])
    axes[0].set_title("Restaurants by Online Delivery Availability")
    axes[0].set_xlabel("Offers Online Delivery")
    axes[0].set_ylabel("Number of Restaurants")

    axes[1].bar(summary["Online Delivery"], summary["Average Rating"], color=["#4c72b0", "#c44e52"])
    axes[1].set_title("Average Rating: With vs Without Online Delivery")
    axes[1].set_xlabel("Offers Online Delivery")
    axes[1].set_ylabel("Average Aggregate Rating")

    plt.tight_layout()
    plt.savefig(f"{CHARTS}/level1_task4_online_delivery.png")
    plt.close()

    return summary


# ---------------------------------------------------------------------------
# LEVEL 2 - TASK 1: RESTAURANT RATINGS
# ---------------------------------------------------------------------------

def level2_task1_rating_distribution(df):
    total = len(df)
    not_rated_count = int((df["Aggregate rating"] == 0).sum())

    bins = [-0.01, 0, 1, 2, 3, 3.5, 4, 4.5, 5]
    labels = ["0 (Not Rated)", "0.1-1.0", "1.1-2.0", "2.1-3.0", "3.1-3.5", "3.6-4.0", "4.1-4.5", "4.6-5.0"]
    df_temp = df.copy()
    df_temp["Rating Range"] = pd.cut(df_temp["Aggregate rating"], bins=bins, labels=labels)

    rating_dist = df_temp["Rating Range"].value_counts().reindex(labels).fillna(0).astype(int)
    rating_summary = pd.DataFrame({
        "Rating Range": rating_dist.index,
        "Restaurant Count": rating_dist.values,
    })
    rating_summary["Percentage (%)"] = (rating_summary["Restaurant Count"] / total * 100).round(2)
    rating_summary.to_csv(f"{RESULTS}/rating_distribution.csv", index=False)

    # Most common rating range including the "Not Rated" bucket
    most_common_overall = rating_summary.sort_values("Restaurant Count", ascending=False).iloc[0]

    # Most common range among rated restaurants only (0 excluded)
    rated_only = rating_summary[rating_summary["Rating Range"] != "0 (Not Rated)"]
    most_common_rated = rated_only.sort_values("Restaurant Count", ascending=False).iloc[0]

    avg_votes = round(df["Votes"].mean(), 2)
    avg_votes_rated_only = round(df[df["Aggregate rating"] > 0]["Votes"].mean(), 2)

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(rating_summary["Rating Range"], rating_summary["Restaurant Count"], color="#4c72b0")
    ax.set_title("Distribution of Aggregate Ratings", fontsize=13)
    ax.set_xlabel("Rating Range")
    ax.set_ylabel("Number of Restaurants")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(f"{CHARTS}/level2_task1_rating_distribution.png")
    plt.close()

    return rating_summary, most_common_overall, most_common_rated, avg_votes, avg_votes_rated_only, not_rated_count


# ---------------------------------------------------------------------------
# LEVEL 2 - TASK 2: CUISINE COMBINATION
# ---------------------------------------------------------------------------

def level2_task2_cuisine_combinations(df):
    df_valid = df.dropna(subset=["Cuisines"]).copy()
    combo_stats = df_valid.groupby("Cuisines").agg(
        Restaurant_Count=("Cuisines", "count"),
        Average_Rating=("Aggregate rating", "mean"),
    ).reset_index()
    combo_stats.rename(columns={"Cuisines": "Cuisine Combination"}, inplace=True)
    combo_stats["Average_Rating"] = combo_stats["Average_Rating"].round(2)
    combo_stats = combo_stats.sort_values("Restaurant_Count", ascending=False).reset_index(drop=True)
    combo_stats.rename(columns={"Restaurant_Count": "Restaurant Count", "Average_Rating": "Average Rating"}, inplace=True)
    combo_stats.to_csv(f"{RESULTS}/cuisine_combinations.csv", index=False)

    most_common_combos = combo_stats.head(10)

    # Reliable comparison: minimum sample threshold of 10 restaurants
    reliable = combo_stats[combo_stats["Restaurant Count"] >= 10].sort_values(
        "Average Rating", ascending=False
    ).reset_index(drop=True)

    fig, ax = plt.subplots(figsize=(11, 6))
    top10 = most_common_combos
    ax.bar(range(len(top10)), top10["Restaurant Count"], color="#4c72b0")
    ax.set_xticks(range(len(top10)))
    ax.set_xticklabels(top10["Cuisine Combination"], rotation=60, ha="right", fontsize=8)
    ax.set_title("Top 10 Most Common Cuisine Combinations", fontsize=13)
    ax.set_xlabel("Cuisine Combination")
    ax.set_ylabel("Number of Restaurants")
    plt.tight_layout()
    plt.savefig(f"{CHARTS}/level2_task2_cuisine_combinations.png")
    plt.close()

    return most_common_combos, reliable


# ---------------------------------------------------------------------------
# LEVEL 2 - TASK 3: GEOGRAPHIC ANALYSIS
# ---------------------------------------------------------------------------

def level2_task3_geographic_analysis(df):
    total = len(df)
    invalid_mask = (
        df["Latitude"].isna() | df["Longitude"].isna() |
        ((df["Latitude"] == 0) & (df["Longitude"] == 0)) |
        (df["Latitude"] < -90) | (df["Latitude"] > 90) |
        (df["Longitude"] < -180) | (df["Longitude"] > 180)
    )
    valid_df = df[~invalid_mask].copy()
    invalid_count = int(invalid_mask.sum())

    # Geographic summary by city (valid coordinates only)
    geo_summary = valid_df.groupby("City").agg(
        Restaurant_Count=("Restaurant ID", "count"),
        Avg_Latitude=("Latitude", "mean"),
        Avg_Longitude=("Longitude", "mean"),
    ).reset_index().sort_values("Restaurant_Count", ascending=False)
    geo_summary.rename(columns={
        "Restaurant_Count": "Restaurant Count",
        "Avg_Latitude": "Average Latitude",
        "Avg_Longitude": "Average Longitude",
    }, inplace=True)
    geo_summary["Average Latitude"] = geo_summary["Average Latitude"].round(4)
    geo_summary["Average Longitude"] = geo_summary["Average Longitude"].round(4)
    geo_summary.to_csv(f"{RESULTS}/geographic_summary.csv", index=False)

    top_concentration_cities = geo_summary.head(10)

    fig, ax = plt.subplots(figsize=(11, 7))
    scatter = ax.scatter(valid_df["Longitude"], valid_df["Latitude"],
                          alpha=0.35, s=12, c=valid_df["Aggregate rating"], cmap="viridis")
    ax.set_title(f"Restaurant Locations by Longitude and Latitude\n({len(valid_df)} restaurants with valid coordinates)", fontsize=13)
    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")
    cbar = plt.colorbar(scatter, ax=ax)
    cbar.set_label("Aggregate Rating")
    plt.tight_layout()
    plt.savefig(f"{CHARTS}/level2_task3_geographic_analysis.png")
    plt.close()

    return geo_summary, top_concentration_cities, invalid_count, valid_df


# ---------------------------------------------------------------------------
# LEVEL 2 - TASK 4: RESTAURANT CHAINS
# ---------------------------------------------------------------------------

def level2_task4_restaurant_chains(df):
    name_counts = df["Restaurant Name"].value_counts()
    chain_names = name_counts[name_counts > 1].index

    chain_df = df[df["Restaurant Name"].isin(chain_names)]

    chain_stats = chain_df.groupby("Restaurant Name").agg(
        Outlet_Count=("Restaurant Name", "count"),
        Average_Rating=("Aggregate rating", "mean"),
        Total_Votes=("Votes", "sum"),
    ).reset_index()
    chain_stats["Average_Votes_per_Outlet"] = (chain_stats["Total_Votes"] / chain_stats["Outlet_Count"]).round(2)
    chain_stats["Average_Rating"] = chain_stats["Average_Rating"].round(2)
    chain_stats.rename(columns={
        "Restaurant Name": "Restaurant Name",
        "Outlet_Count": "Outlet Count",
        "Average_Rating": "Average Rating",
        "Total_Votes": "Total Votes",
        "Average_Votes_per_Outlet": "Average Votes per Outlet",
    }, inplace=True)
    chain_stats = chain_stats.sort_values("Outlet Count", ascending=False).reset_index(drop=True)
    chain_stats.to_csv(f"{RESULTS}/restaurant_chains.csv", index=False)

    most_outlets = chain_stats.sort_values("Outlet Count", ascending=False).head(10)
    highly_rated = chain_stats[chain_stats["Outlet Count"] >= 5].sort_values("Average Rating", ascending=False).head(10)
    most_votes = chain_stats.sort_values("Total Votes", ascending=False).head(10)

    fig, ax = plt.subplots(figsize=(11, 6))
    ax.bar(most_outlets["Restaurant Name"], most_outlets["Outlet Count"], color="#4c72b0")
    ax.set_title("Top 10 Repeated Restaurant Names by Outlet Count\n(Operational proxy for restaurant chains)", fontsize=13)
    ax.set_xlabel("Restaurant Name")
    ax.set_ylabel("Number of Outlets")
    plt.xticks(rotation=60, ha="right")
    plt.tight_layout()
    plt.savefig(f"{CHARTS}/level2_task4_restaurant_chains.png")
    plt.close()

    return chain_stats, most_outlets, highly_rated, most_votes


# ---------------------------------------------------------------------------
# MAIN
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    df = load_and_audit("Dataset.csv")

    print("\n" + "=" * 70)
    print("LEVEL 1 - TASK 1: TOP CUISINES")
    print("=" * 70)
    top3, all_cuisines = level1_task1_top_cuisines(df)
    print(top3)

    print("\n" + "=" * 70)
    print("LEVEL 1 - TASK 2: CITY ANALYSIS")
    print("=" * 70)
    city_summary, top_city_count, top_city_rating = level1_task2_city_analysis(df)
    print("City with most restaurants:", top_city_count["City"], top_city_count["Restaurant Count"])
    print("City with highest average rating:", top_city_rating["City"], top_city_rating["Average Rating"])

    print("\n" + "=" * 70)
    print("LEVEL 1 - TASK 3: PRICE RANGE DISTRIBUTION")
    print("=" * 70)
    price_summary = level1_task3_price_range(df)
    print(price_summary)

    print("\n" + "=" * 70)
    print("LEVEL 1 - TASK 4: ONLINE DELIVERY")
    print("=" * 70)
    delivery_summary = level1_task4_online_delivery(df)
    print(delivery_summary)

    print("\n" + "=" * 70)
    print("LEVEL 2 - TASK 1: RESTAURANT RATINGS")
    print("=" * 70)
    (rating_summary, most_common_overall, most_common_rated,
     avg_votes, avg_votes_rated, not_rated_count) = level2_task1_rating_distribution(df)
    print(rating_summary)
    print("Average votes (all restaurants):", avg_votes)
    print("Average votes (rated restaurants only):", avg_votes_rated)

    print("\n" + "=" * 70)
    print("LEVEL 2 - TASK 2: CUISINE COMBINATIONS")
    print("=" * 70)
    most_common_combos, reliable_combos = level2_task2_cuisine_combinations(df)
    print(most_common_combos)

    print("\n" + "=" * 70)
    print("LEVEL 2 - TASK 3: GEOGRAPHIC ANALYSIS")
    print("=" * 70)
    geo_summary, top_geo_cities, invalid_count, valid_df = level2_task3_geographic_analysis(df)
    print("Invalid/missing coordinate rows excluded:", invalid_count)
    print(top_geo_cities)

    print("\n" + "=" * 70)
    print("LEVEL 2 - TASK 4: RESTAURANT CHAINS")
    print("=" * 70)
    chain_stats, most_outlets, highly_rated, most_votes = level2_task4_restaurant_chains(df)
    print(most_outlets)

    print("\nAll charts saved to charts/ and result tables saved to results/")
