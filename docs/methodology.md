# Methodology

1. Generate reproducible synthetic records with NumPy and a fixed seed.
2. Load CSV with Pandas and parse dates.
3. Validate schema, nulls, numeric types, positive input, non-negative output and mass balance.
4. Calculate yield and scrap from mass totals.
5. Compare lines using weighted yield: total accepted output / total input.
6. Summarise trends, defect categories, shifts and grades.
7. Visualise descriptive relationships in Streamlit.

Weighted yield accounts for different batch sizes.
