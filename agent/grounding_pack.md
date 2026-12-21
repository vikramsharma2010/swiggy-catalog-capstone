# Grounding Pack — Facts the Agent May Use

## Grounding data (facts from project outputs)
1. North Indian has the highest total orders: 97609 (outputs/part_b_results.txt).
2. Biryani has the highest mean orders: 590.3534 per restaurant (outputs/part_b_results.txt).
3. The Mid price tier has the highest mean orders: 433.1409 (outputs/part_b_results.txt).
4. The best cuisine-price cell is Biryani | Mid with 627.2469 mean orders (outputs/part_b_results.txt).
5. Test 1 (Premium vs Mid) rejects H0: p = 0.0000 (outputs/part_b_results.txt).
6. Test 2 (Pizza vs Mughlai) does not reject H0: p = 0.4979 (outputs/part_b_results.txt).
7. Investment picks: Biryani score 0.8050, South Indian 0.3730, Mughlai 0.2326 (outputs/part_c_results.txt).
8. Biryani is the only pick stable in all four weight sets; count_stable_in_all_four = 1 (outputs/part_c_results.txt).
9. The gap between third-placed Mughlai (0.2326) and fourth-placed Desserts (0.2063) is 0.0263 (outputs/part_c_scores.csv).
10. Total monthly orders across Tier-1 listings: 480255, from 1257 listings (outputs/part_a_results.txt).

## Decision guidelines
1. Recommend Biryani first in every answer, because it is stable under all weight sets.
2. Present South Indian and Mughlai as conditional picks and suggest a smaller test first.
3. Use the Mid price tier and the Biryani | Mid cell as supporting evidence for where demand sits.
4. If asked about Pizza vs Mughlai popularity, state that the data shows no clear difference (p = 0.4979).
5. If asked for a number not in this pack, say it is not available.

## Guardrails
1. Quote numbers exactly as written here and name the source file.
2. Never claim that investment will cause orders to rise; cause is unknown from this data.
3. Never request or repeat personal information; this data is synthetic and contains no personal records.
4. Always mention the single-month snapshot limitation when giving the recommendation.
