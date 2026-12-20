# Data Dictionary — restaurants_raw.csv

Table: restaurants_raw (one row per restaurant listing; 1665 raw rows, 45 exact duplicate rows removed in cleaning).

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| restaurants_raw | restaurant_id | Unique ID of the restaurant listing | Integer ID | Data team | Duplicate rows can repeat the same ID, so counts must use de-duplicated rows (45 duplicates found). |
| restaurants_raw | restaurant_name | Name of the restaurant as listed | Text | Catalog team | The same restaurant may appear with small spelling changes, so name alone cannot identify a listing. |
| restaurants_raw | city | City where the restaurant is located | 12 cities after cleaning; 8 Tier-1 cities used | Catalog team | 24 different spellings before cleaning (for example Bangalore and Bengaluru), so one city can split into many groups. |
| restaurants_raw | cuisine | Main cuisine type of the restaurant | 12 cuisines after cleaning | Category team | 21 different spellings before cleaning, so cuisine groups can split and totals become wrong. |
| restaurants_raw | price_for_two | Average cost for two people | INR; values above 3000 treated as impossible | Category team | 13 rows had price above 3000 (price multiplied by 10), which would distort price tiers if not replaced. |
| restaurants_raw | rating | Average customer rating of the restaurant | 0 to 5 stars | Quality team | 109 blank ratings and 14 impossible ratings above 5, so averages need cleaning before use. |
| restaurants_raw | rating_count | Number of customer ratings received | Count, zero or more | Quality team | A high rating from very few ratings can look better than it really is. |
| restaurants_raw | monthly_orders | Orders received in one month | Orders per month; negative values impossible | Category team | 13 rows had negative orders, which would reduce totals wrongly if kept. |
| restaurants_raw | is_chain | Whether the restaurant belongs to a chain | 1 = chain, 0 = not chain | Partnerships team | 89 rows used spellings other than exactly Yes or No, so chain counts need standardisation first. |
