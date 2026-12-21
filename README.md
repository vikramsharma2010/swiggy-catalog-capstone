# Swiggy Restaurant Catalog Decision Pack

Domain: Online Food Delivery (Swiggy)

## Problem
Swiggy's team has to decide which cuisines and price levels should get more investment in Tier-1 cities. This project cleans one month of synthetic restaurant listing data, measures where orders come from, scores every cuisine for investment, and recommends three cuisines with an honest statement of confidence.

## Headline findings
- Investment picks: Biryani (score 0.8050), South Indian (0.3730), Mughlai (0.2326).
- Biryani is the only pick stable under all four weight sets; South Indian and Mughlai are conditional picks.
- The Mid price tier leads with 433.1409 mean orders; the best cuisine-price cell is Biryani | Mid (627.2469).
- Tier-1 catalog: 1257 listings, 480255 monthly orders.

## Repository map
- `generate_data.py`, `helpers.py` — provided starter files, committed verbatim.
- `requirements.txt` — Python packages needed to run the code.
- `code/part_a.py` — data cleaning, KPI inputs, writes outputs/part_a_results.txt.
- `code/part_b.py` — cuisine and price-tier diagnosis, two Welch tests.
- `code/part_c.py` — investment scoring and sensitivity checks.
- `outputs/` — result files and tables produced by the code.
- `docs/` — kpi_tree.md, data_dictionary.md, part_b_findings.md, part_c_findings.md, chart_spec.md, executive_memo.md.
- `agent/` — agent_spec.md, grounding_pack.md, baseline_run.md, run_1.md, verification_log.md.

## How to reproduce
1. Install packages: `pip install -r requirements.txt`
2. Generate the data: `python3 generate_data.py`
3. Run in order: `python3 code/part_a.py`, then `python3 code/part_b.py`, then `python3 code/part_c.py`.
4. Data fingerprint check: 1665 rows, sum of monthly_orders 538485, sum of price_for_two 800700.

## Cleaning rules and why each is reasonable
1. Exact duplicate rows are dropped, keeping the first copy, because a repeated row would count one restaurant twice.
2. City and cuisine spellings are standardised to one spelling per value, because "Bangalore" and "Bengaluru" are the same city and must be counted together.
3. Impossible values (rating above 5, price above 3000, negative orders) are replaced with the column median, because the median is not pulled by extreme wrong values; these medians were computed on the de-duplicated table before any replacement.
4. Blank ratings are filled with the mean of observed ratings, computed after impossible values were replaced and before filling, because it uses only believable ratings.
5. Only the eight Tier-1 cities are kept, because the decision concerns Tier-1 catalog investment.
6. Price tiers use fixed cut-offs (Budget below INR 300, Mid 300–599, Premium 600–999, Luxe 1000 and above), because fixed bands make restaurants comparable.

## AI-assistance disclosure
I used an AI assistant to help draft and debug the Python code, as the brief allows, and I personally verified all outputs and numbers against the project results. All written answers in this repository are my own work, and I can explain every line of code and every number in this repository.
