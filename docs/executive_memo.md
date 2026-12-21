# Executive Memo — Swiggy Catalog Investment

To: Swiggy Category Team
From: Catalog Analytics
Owner: Vikram Sharma, Catalog Analytics
Date: 21 December 2026

## Problem
Using a single month of listing data across 1257 restaurants and 480255 monthly orders, Swiggy needs to decide which cuisines and price bands merit greater catalog investment in Tier-1 cities.

## Challenge
Raw order totals can be misleading because North Indian leads on volume (97609) largely due to higher restaurant counts. Category rankings must balance per-restaurant demand, ratings, and headroom, while accounting for tighter competition around third place; observed patterns are correlational, so cause unknown.

## Resolution
Invest first in Biryani (score 0.8050), which also has the highest mean orders per restaurant (590.3534) and the strongest cuisine-price cell, Biryani | Mid (627.2469). Add South Indian (score 0.3730) and Mughlai (score 0.2326) as conditional picks: start with smaller tests, because only Biryani stays in the top three under all four weight sets. Prioritise the Mid price tier (mean 433.1409 orders; median price for two in the cleaned data is INR 370), since Premium does not beat Mid in Test 1 (p = 0.0000). Pizza and Mughlai show no clear difference (p = 0.4979), so do not rank one above the other on popularity.

## Caveat
Mughlai (0.2326) leads fourth-placed Desserts (0.2063) by only 0.0263, and because this reflects a single-month snapshot, seasonality is unobserved and cause unknown for these patterns; reassess conditional picks after one month of pilot results before scaling.
