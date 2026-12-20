import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")
from part_b import build_part_b
from helpers import fmt

def build_part_c():
    cuisine, _, _, _ = build_part_b()
    c = cuisine.copy()
    for col in ["mean_orders", "mean_rating", "restaurants"]:
        c["z_" + col] = (c[col] - c[col].mean()) / c[col].std()
    c["score"] = 0.50 * c["z_mean_orders"] + 0.30 * c["z_mean_rating"] - 0.20 * c["z_restaurants"]
    c = c.sort_values("score", ascending=False)
    scores = c[["cuisine", "z_mean_orders", "z_mean_rating", "z_restaurants", "score"]]
    base_top3 = scores.head(3)["cuisine"].tolist()
    sets = {"demand": (0.70, 0.20, -0.10), "quality": (0.30, 0.50, -0.20), "headroom": (0.40, 0.20, -0.40)}
    tops = {}
    for name, (w1, w2, w3) in sets.items():
        s = w1 * c["z_mean_orders"] + w2 * c["z_mean_rating"] + w3 * c["z_restaurants"]
        tops[name] = c.assign(s=s).sort_values("s", ascending=False).head(3)["cuisine"].tolist()
    stable = [x for x in base_top3 if all(x in tops[n] for n in tops)]
    results = {
        "pick_1": base_top3[0], "pick_2": base_top3[1], "pick_3": base_top3[2],
        "pick_1_score": scores.iloc[0]["score"], "pick_2_score": scores.iloc[1]["score"], "pick_3_score": scores.iloc[2]["score"],
        "top3_demand": "; ".join(tops["demand"]),
        "top3_quality": "; ".join(tops["quality"]),
        "top3_headroom": "; ".join(tops["headroom"]),
        "stable_in_all_four": "; ".join(stable) if stable else "none",
        "count_stable_in_all_four": len(stable),
    }
    return scores, results

KEY_ORDER = ["pick_1", "pick_2", "pick_3", "pick_1_score", "pick_2_score", "pick_3_score", "top3_demand", "top3_quality", "top3_headroom", "stable_in_all_four", "count_stable_in_all_four"]

if __name__ == "__main__":
    scores, results = build_part_c()
    scores.to_csv("outputs/part_c_scores.csv", index=False, float_format="%.4f")
    with open("outputs/part_c_results.txt", "w") as f:
        for k in KEY_ORDER:
            f.write(f"{k} = {fmt(results[k])}\n")
    print("part C outputs written")
