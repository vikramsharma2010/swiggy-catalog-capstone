# KPI Tree — Swiggy Restaurant Catalog (Tier-1 cities)

## North Star
- Monthly orders across Tier-1 listings (total_monthly_orders) = 480255 orders per month.
- Identity: 480255 = 1257 x 382.0644 (tier1_rows x mean_monthly_orders). The product is 480254.95 before rounding, so the small difference is only rounding.

## Influencing metrics
- Number of Tier-1 listings (tier1_rows) = 1257. Formula: count of cleaned Tier-1 rows. Owner: Catalog team. It moves the North Star because every new listing adds its own monthly orders to the total.
- Mean monthly orders per listing (mean_monthly_orders) = 382.0644. Formula: total_monthly_orders / tier1_rows. Owner: Category team. It moves the North Star because if each listing gets more orders on average, the total rises even when the number of listings stays the same.
- Chain share = 245 / 1257 = 0.1949. Formula: chain_restaurants / tier1_rows. Owner: Partnerships team. It moves the North Star because chain restaurants are known brands, so customers may order more from them.

## Guardrails
- Mean clean rating (mean_rating_clean) = 4.0872. Owner: Quality team. Pushing orders could damage it because adding weak restaurants only to raise orders can lower food quality and pull the average rating down.
- Chain share = 0.1949. Owner: Partnerships team. Pushing orders could damage it because adding only chains for quick orders can push out local restaurants and reduce variety.
- Blank-rating share = 109 / 1620 = 0.0673. Formula: blank_rating / rows_after_dedupe. Owner: Data team. Pushing orders could damage it because adding listings in a hurry leaves ratings incomplete, so the data becomes less trustworthy.

## Nature of this analysis
This analysis is descriptive because it describes the present catalog numbers without predicting future orders. Part C adds a scoring method that recommends which cuisines deserve more catalog investment.
