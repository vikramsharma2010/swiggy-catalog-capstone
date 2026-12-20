# Part B Findings — Where the Orders Are

## (a) Top cuisines
North Indian is first by total orders with 97609 orders. Biryani is first by mean orders with 590.3534 orders per restaurant. They differ because North Indian has more restaurants (192) while Biryani has fewer (116), so North Indian wins on total volume but Biryani wins on average per restaurant.

## (b) Leading price tier and best cell
The Mid price tier leads with 433.1409 mean orders. The best cuisine-price cell is Biryani | Mid with 627.2469 mean orders.

## (c) Test 1 — Premium vs Mid
H0: mean orders of Premium restaurants are greater than or equal to mean orders of Mid restaurants. H1: Premium mean orders are less than Mid mean orders. The p-value is 0.0000, which is below alpha 0.05, so we reject H0. A Type I error here would mean wrongly concluding Premium gets fewer orders when it really does not, which could make the team under-invest in premium listings by mistake.

## (d) Test 2 — Pizza vs Mughlai
The p-value is 0.4979, above alpha 0.05, so we do not reject H0. Failing to reject H0 is not proof that Pizza does at least as well as Mughlai, and it is not proof the two cuisines are equal; it only means this data gives no clear evidence of a difference. A Type II error here would mean missing a real difference between Pizza and Mughlai because the test did not detect it.

## (e) Lurking variable
One lurking variable is cuisine mix: Mid tier may contain more high-demand cuisines like Biryani and North Indian, so the tier pattern may reflect cuisine, not price causing the orders. This is correlation, not causation.
