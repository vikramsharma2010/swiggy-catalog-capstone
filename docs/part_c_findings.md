# Part C Findings — Investment Recommendation

## (a) Recommended cuisines
1. Biryani — mean_orders 590.3534, mean_rating 4.1004, restaurants 116, score 0.8050.
2. South Indian — mean_orders 442.5410, mean_rating 4.1838, restaurants 122, score 0.3730.
3. Mughlai — mean_orders 332.2267, mean_rating 4.2032, restaurants 75, score 0.2326.

## (b) Stability under alternative weights
Biryani is stable: it stays in the top three under the base, demand, quality and headroom weights. South Indian and Mughlai are not stable: South Indian drops out under quality and headroom weights, and Mughlai drops out under demand and quality weights. For a non-stable pick, the team should treat the investment as conditional — start with a smaller test and review orders before committing fully.

## (c) Gap between third and fourth
The gap between third-placed Mughlai (0.2326) and fourth-placed Desserts (0.2063) is only 0.0263, so the third pick is close and could change with small changes in weights or data.

## (d) Caveats
These scores show association, not causation: a high score does not prove that adding restaurants of that cuisine will cause more orders. The data is a single monthly snapshot of listings, so seasonal or trend effects cannot be seen.
