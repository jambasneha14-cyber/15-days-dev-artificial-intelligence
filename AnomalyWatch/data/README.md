# AnomalyWatch · Data guide

[AI4I 2020 Predictive Maintenance Dataset](https://doi.org/10.24432/C5HS5C), UCI Machine Learning Repository (2020), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original synthetic CSV is redistributed unchanged in raw/ai4i2020.csv. See also S. Matzka, *Explainable Artificial Intelligence for Predictive Maintenance Applications* (2020).

10,000 rows × 14 fields. The first row is `1,M14860,M,298.1,308.6,1551,42.8,0,0,0,0,0,0,0`.

|Column|Type and interpretation|
|---|---|
|UDI|Integer row identifier|
|Product ID|String product identifier|
|Type|Quality tier L, M or H|
|Air temperature [K]|Float ambient Kelvin|
|Process temperature [K]|Float process Kelvin|
|Rotational speed [rpm]|Integer revolutions per minute|
|Torque [Nm]|Float newton-metres|
|Tool wear [min]|Integer elapsed tool use in minutes|
|Machine failure|Binary evaluation target|
|TWF|Binary tool wear failure|
|HDF|Binary heat dissipation failure|
|PWF|Binary power failure|
|OSF|Binary overstrain failure|
|RNF|Binary random failure|

Only the five physical measurements enter the model. Preserve row order. Train on rows 1–8,000 and transform 8,001–10,000 using training medians and training standardization. Failure modes are excluded from both fitting and threshold selection. The sequence models simulated conditions rather than a live plant.

