# Chart Specification

## Chart 1 — Mean orders by cuisine
Question answered: which cuisines get the most orders per restaurant?
Chart type: horizontal bar chart. Justifying rule: comparison — bars compare one value across categories.
Axes: x-axis mean monthly orders per restaurant (orders/month), y-axis cuisine (12 categories), sorted descending.
Baseline: x-axis starts at zero, because bar lengths must stay proportional to values; a truncated axis would exaggerate differences (lie factor above 1).
Colour: single hue for all bars with the top three picks in a darker shade of the same hue; colour-blind-friendly blue palette, no rainbow.
Values (from outputs/part_b_cuisine_table.csv):
| cuisine | mean_orders |
| --- | --- |
| Biryani | 590.3534 |
| North Indian | 508.3802 |
| Fast Food | 465.7677 |
| South Indian | 442.5410 |
| Chinese | 380.2979 |
| Mughlai | 332.2267 |
| Pizza | 332.1134 |
| Street Food | 282.4583 |
| Bakery | 242.1571 |
| Desserts | 219.3750 |
| Continental | 160.9846 |
| Healthy Bowls | 150.2679 |

## Chart 2 — Mean orders by price tier
Question answered: which price tier gets the most orders per restaurant?
Chart type: vertical bar chart. Justifying rule: comparison across four ordered categories.
Axes: x-axis price tier (Budget, Mid, Premium, Luxe in price order), y-axis mean monthly orders per restaurant (orders/month).
Baseline: y-axis starts at zero so the Mid advantage is shown honestly, not exaggerated.
Colour: one hue with saturation increasing with mean orders (ordered magnitude shown by saturation), colour-blind-friendly, no rainbow.
Values (from outputs/part_b_tier_table.csv):
| price_tier | mean_orders |
| --- | --- |
| Budget | 361.4941 |
| Mid | 433.1409 |
| Premium | 325.3695 |
| Luxe | 172.4222 |

## Chart 3 — Investment score by cuisine
Question answered: which cuisines should receive catalog investment?
Chart type: horizontal bar chart with a zero reference line. Justifying rule: comparison of scores, including negative scores.
Axes: x-axis investment score (unitless z-score combination), y-axis cuisine sorted by score descending.
Baseline: axis crosses zero and bars extend both ways, because negative scores are meaningful; hiding them would distort the ranking.
Colour: top three picks in dark blue, remaining cuisines in light grey-blue; colour-blind-friendly, no rainbow.
Values (from outputs/part_c_scores.csv):
| cuisine | score |
| --- | --- |
| Biryani | 0.8050 |
| South Indian | 0.3730 |
| Mughlai | 0.2326 |
| Desserts | 0.2063 |
| Bakery | 0.1634 |
| North Indian | 0.0914 |
| Pizza | -0.1612 |
| Healthy Bowls | -0.2448 |
| Fast Food | -0.2628 |
| Street Food | -0.2928 |
| Chinese | -0.3842 |
| Continental | -0.5259 |

## Dashboard layout
The three charts sit in a tiled layout: Chart 3 (investment score) large at the top, Charts 1 and 2 side by side below it. Selecting a cuisine in Chart 3 filters Charts 1 and 2 to highlight that cuisine and its best price tier. The reader gets one filter: price tier, which updates Chart 1 to show mean orders within the chosen tier.
