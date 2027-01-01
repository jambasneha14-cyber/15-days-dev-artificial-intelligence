# IssueMind · Data guide

Original synthetic reports for this exercise, generated with deterministic product and symptom combinations. No personal or GitHub account data was collected. No separate third-party data licence applies. Run `python generate_data.py` to overwrite both supplied tables.

**raw/issues.csv** has 500 rows and eight fields. Each product has ten failure scenarios. Four accounts of each defect share a group, while a fifth describes a different problem. The same report structures recur across products.

|Field|Meaning|
|---|---|
|issue_id|Integer primary key starting at 1|
|repository|Fictional demo namespace and product slug|
|title|Short text summary|
|description|Narrative, reproduction steps or question|
|category|One of ten symptom families|
|status|Open or closed, for display|
|created_at|Synthetic ISO date|
|duplicate_group|String class shared by duplicates, blank for 100 singletons|

**raw/duplicate_pairs.csv** contains 600 directed examples. Integer issue_a is a held-out query, integer issue_b identifies a candidate and is_duplicate is a binary target. Example `4,1,1` pairs two invoice reports, while `4,5,0` is a different symptom. No group, date, ID or target enters the features. The balanced pair sample does not represent real duplicate prevalence. Normalize case, extract word tokens and use the joined title and body. Evaluation fits IDF on 400 candidates. Interactive search indexes all 500 records.

