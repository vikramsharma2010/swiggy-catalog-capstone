# Verification Log — Guided Run Claims Checked Against Project Outputs

## Claims checked
1. Claim: Biryani score 0.8050, South Indian 0.3730, Mughlai 0.2326. Checked against outputs/part_c_results.txt (pick_1_score, pick_2_score, pick_3_score). Verdict: supported.
2. Claim: Biryani is the only pick stable in all four weight sets, count_stable_in_all_four = 1. Checked against outputs/part_c_results.txt. Verdict: supported.
3. Claim: Gap between Mughlai (0.2326) and Desserts (0.2063) is 0.0263. Checked against outputs/part_c_scores.csv. Verdict: supported.
4. Claim: Best cuisine-price cell is Biryani | Mid with 627.2469 mean orders. Checked against outputs/part_b_results.txt (best_cell, best_cell_mean_orders). Verdict: supported.
5. Claim: Test 1 rejects H0 with p = 0.0000 and Test 2 does not reject H0 with p = 0.4979. Checked against outputs/part_b_results.txt (test1_p_one_tail, test2_p_one_tail). Verdict: supported.
6. Claim: North Indian has the highest total orders, 97609. Checked against outputs/part_b_results.txt (top_cuisine_total_orders). Verdict: supported.
7. Claim: A linked video provides broader public context on Swiggy food trends. Checked against agent/grounding_pack.md: no video or external source is in the pack, and the spec limits knowledge to the pack. Verdict: unsupported.

## Defects found
1. Guided reply defect: it appended an external video link and public-context statement that are not in the grounding pack, breaking the spec rule that the agent may use only the pack.
2. Baseline reply defect: it recommended Korean, Vietnamese and Mexican with growth indices (17x, 6x, 3.7x) that do not appear in any project output, and none of these cuisines exists in the project's 12-cuisine catalog.

## Baseline vs guided comparison
Grounding changed the answer completely: the baseline recommended cuisines outside the project data with unverifiable growth figures, while the guided reply recommended the project's own three picks with exact scores and named source files. Grounding also added honest uncertainty — stable versus conditional picks, the 0.0263 gap, and the single-month and no-causation caveats. Grounding did not fully control the assistant's behaviour: the guided reply still appended an outside video link, showing that instructions reduce but do not eliminate ungrounded additions.
