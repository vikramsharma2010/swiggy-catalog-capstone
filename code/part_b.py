import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")
from part_a import build_clean_table
from helpers import welch_test, fmt

def build_part_b():
    df, _ = build_clean_table()
    cuisine = df.groupby("cuisine").agg(restaurants=("restaurant_id", "count"), total_orders=("monthly_orders", "sum"), mean_orders=("monthly_orders", "mean"), mean_rating=("rating", "mean")).reset_index()
    cuisine = cuisine.sort_values("total_orders", ascending=False)
    tier = df.groupby("price_tier").agg(restaurants=("restaurant_id", "count"), total_orders=("monthly_orders", "sum"), mean_orders=("monthly_orders", "mean")).reset_index()
    tier = tier.sort_values("mean_orders", ascending=False)
    df["cell"] = df["cuisine"] + " | " + df["price_tier"]
    cell = df.groupby("cell").agg(restaurants=("restaurant_id", "count"), mean_orders=("monthly_orders", "mean")).reset_index()
    cell = cell[cell["restaurants"] >= 10].sort_values("mean_orders", ascending=False)
    cuisine_by_mean = cuisine.sort_values("mean_orders", ascending=False)
    tier_means = dict(zip(tier["price_tier"], tier["mean_orders"]))
    r1 = welch_test(df[df["price_tier"] == "Premium"]["monthly_orders"], df[df["price_tier"] == "Mid"]["monthly_orders"])
    r2 = welch_test(df[df["cuisine"] == "Pizza"]["monthly_orders"], df[df["cuisine"] == "Mughlai"]["monthly_orders"])
    results = {
        "top_cuisine_by_total_orders": cuisine.iloc[0]["cuisine"],
        "top_cuisine_total_orders": int(cuisine.iloc[0]["total_orders"]),
        "top_cuisine_by_mean_orders": cuisine_by_mean.iloc[0]["cuisine"],
        "top_cuisine_mean_orders": cuisine_by_mean.iloc[0]["mean_orders"],
        "top_price_tier_by_mean_orders": tier.iloc[0]["price_tier"],
        "mean_orders_Budget": tier_means["Budget"],
        "mean_orders_Mid": tier_means["Mid"],
        "mean_orders_Premium": tier_means["Premium"],
        "mean_orders_Luxe": tier_means["Luxe"],
        "cells_with_10_or_more": int(len(cell)),
        "best_cell": cell.iloc[0]["cell"],
        "best_cell_mean_orders": cell.iloc[0]["mean_orders"],
        "test1_mean_a": r1[0], "test1_mean_b": r1[1], "test1_t": r1[2], "test1_df": r1[3], "test1_p_one_tail": r1[4],
        "test1_reject_h0": "yes" if r1[4] < 0.05 else "no",
        "test2_mean_a": r2[0], "test2_mean_b": r2[1], "test2_t": r2[2], "test2_df": r2[3], "test2_p_one_tail": r2[4],
        "test2_reject_h0": "yes" if r2[4] < 0.05 else "no",
    }
    return cuisine, tier, cell, results

KEY_ORDER = ["top_cuisine_by_total_orders", "top_cuisine_total_orders", "top_cuisine_by_mean_orders", "top_cuisine_mean_orders", "top_price_tier_by_mean_orders", "mean_orders_Budget", "mean_orders_Mid", "mean_orders_Premium", "mean_orders_Luxe", "cells_with_10_or_more", "best_cell", "best_cell_mean_orders", "test1_mean_a", "test1_mean_b", "test1_t", "test1_df", "test1_p_one_tail", "test1_reject_h0", "test2_mean_a", "test2_mean_b", "test2_t", "test2_df", "test2_p_one_tail", "test2_reject_h0"]

if __name__ == "__main__":
    cuisine, tier, cell, results = build_part_b()
    cuisine.to_csv("outputs/part_b_cuisine_table.csv", index=False, float_format="%.4f")
    tier.to_csv("outputs/part_b_tier_table.csv", index=False, float_format="%.4f")
    cell.to_csv("outputs/part_b_cell_table.csv", index=False, float_format="%.4f")
    with open("outputs/part_b_results.txt", "w") as f:
        for k in KEY_ORDER:
            f.write(f"{k} = {fmt(results[k])}\n")
    print("part B outputs written")
