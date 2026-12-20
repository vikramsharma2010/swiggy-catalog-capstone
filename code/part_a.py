import sys
sys.path.insert(0, ".")

from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


def clean_city(value):
    text = str(value).strip().lower()
    synonyms = {"bangalore": "Bengaluru", "new delhi": "Delhi", "bombay": "Mumbai",
                "calcutta": "Kolkata", "madras": "Chennai"}
    if text in synonyms:
        return synonyms[text]
    return text.title()


def clean_cuisine(value):
    text = str(value).strip().lower().replace("-", " ")
    if text == "fastfood":
        text = "fast food"
    return text.title()


def clean_chain(value):
    text = str(value).strip().lower()
    if text in ("yes", "y"):
        return 1
    return 0


def price_tier(price):
    if price < 300:
        return "Budget"
    if price < 600:
        return "Mid"
    if price < 1000:
        return "Premium"
    return "Luxe"


def build_clean_table():
    df = load_csv("data/restaurants_raw.csv")
    results = {}
    results["raw_rows"] = len(df)

    df2 = drop_exact_duplicates(df)
    results["rows_after_dedupe"] = len(df2)
    results["duplicate_rows"] = len(df) - len(df2)

    results["blank_rating"] = int(df2["rating"].isna().sum())
    results["impossible_rating"] = int((df2["rating"] > 5).sum())
    results["impossible_price"] = int((df2["price_for_two"] > 3000).sum())
    results["negative_orders"] = int((df2["monthly_orders"] < 0).sum())
    results["distinct_city_spellings_before"] = count_distinct(df2["city"])
    results["distinct_cuisine_spellings_before"] = count_distinct(df2["cuisine"])

    df2 = df2.copy()
    df2["city"] = df2["city"].map(clean_city)
    df2["cuisine"] = df2["cuisine"].map(clean_cuisine)
    df2["is_chain"] = df2["is_chain"].map(clean_chain)
    results["distinct_city_after"] = count_distinct(df2["city"])
    results["distinct_cuisine_after"] = count_distinct(df2["cuisine"])

    median_valid_rating = df2.loc[df2["rating"] <= 5, "rating"].median()
    median_valid_price = df2.loc[df2["price_for_two"] <= 3000, "price_for_two"].median()
    median_valid_orders = df2.loc[df2["monthly_orders"] >= 0, "monthly_orders"].median()
    results["median_valid_rating"] = median_valid_rating
    results["median_valid_price"] = median_valid_price
    results["median_valid_orders"] = median_valid_orders

    df2.loc[df2["rating"] > 5, "rating"] = median_valid_rating
    df2.loc[df2["price_for_two"] > 3000, "price_for_two"] = median_valid_price
    df2.loc[df2["monthly_orders"] < 0, "monthly_orders"] = median_valid_orders

    mean_rating_observed = df2["rating"].mean()
    results["mean_rating_observed"] = mean_rating_observed
    df2["rating"] = df2["rating"].fillna(mean_rating_observed)

    tier1_cities = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]
    df_tier1 = df2[df2["city"].isin(tier1_cities)].copy()
    results["tier1_rows"] = len(df_tier1)
    results["tier2_rows_excluded"] = len(df2) - len(df_tier1)
    results["chain_restaurants"] = int((df_tier1["is_chain"] == 1).sum())

    df_tier1["price_tier"] = df_tier1["price_for_two"].map(price_tier)
    results["tier_Budget"] = int((df_tier1["price_tier"] == "Budget").sum())
    results["tier_Mid"] = int((df_tier1["price_tier"] == "Mid").sum())
    results["tier_Premium"] = int((df_tier1["price_tier"] == "Premium").sum())
    results["tier_Luxe"] = int((df_tier1["price_tier"] == "Luxe").sum())

    results["total_monthly_orders"] = int(df_tier1["monthly_orders"].sum())
    results["mean_monthly_orders"] = df_tier1["monthly_orders"].mean()
    results["mean_rating_clean"] = df_tier1["rating"].mean()

    return df_tier1, results


KEY_ORDER = ["raw_rows", "duplicate_rows", "rows_after_dedupe", "blank_rating",
             "impossible_rating", "impossible_price", "negative_orders",
             "distinct_city_spellings_before", "distinct_cuisine_spellings_before",
             "distinct_city_after", "distinct_cuisine_after",
             "median_valid_rating", "median_valid_price", "median_valid_orders",
             "mean_rating_observed", "tier1_rows", "tier2_rows_excluded",
             "chain_restaurants", "tier_Budget", "tier_Mid", "tier_Premium", "tier_Luxe",
             "total_monthly_orders", "mean_monthly_orders", "mean_rating_clean"]


if __name__ == "__main__":
    df_tier1, results = build_clean_table()

    raw = load_csv("data/restaurants_raw.csv")
    with open("outputs/fingerprint.txt", "w") as f:
        f.write(f"restaurants_raw.csv rows = {len(raw)}\n")
        f.write(f"sum of monthly_orders = {int(raw['monthly_orders'].sum())}\n")
        f.write(f"sum of price_for_two = {int(raw['price_for_two'].sum())}\n")

    with open("outputs/part_a_results.txt", "w") as f:
        for key in KEY_ORDER:
            f.write(f"{key} = {fmt(results[key])}\n")

    print("outputs written")
