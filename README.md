# Manufacturing Quality Analytics

**Project owner: Rohit Rohilla** · [@rohitrohilla58](https://github.com/rohitrohilla58)

Portfolio project exploring synthetic manufacturing production and quality data with Python, Pandas, NumPy, SQL, Matplotlib and Streamlit.

## Run
```bash
python -m venv .venv
pip install -r requirements.txt
python scripts/generate_data.py
python -m src.analysis
streamlit run dashboard.py
```

**KPIs:** Yield = accepted output / input × 100. Scrap = scrap / input × 100.

**Data disclaimer:** records are synthetic and generated for demonstration. They are not plant, NIT Srinagar, IIT Ropar, BHEL, PGCIL or employer data. Simulated associations do not establish causation.


## Architecture

Generate CSV → load with Pandas → validate schema and mass balance → calculate KPIs → analyse with SQL and Streamlit.


## Architecture

Generate CSV → load with Pandas → validate schema and mass balance → calculate KPIs → analyse with SQL and Streamlit.


## Synthetic data

Records include date, line, shift, grade, temperature, pressure, speed, operator experience, input, accepted output, scrap and defect labels. A fixed seed makes generation reproducible.


## Data dictionary

date is batch date; line, shift and grade are categories; temperature_c is °C; pressure_bar is bar; line_speed_m_min is m/min; mass fields are tonnes.


## Validation

Checks cover required columns, empty data, nulls, numeric types, positive input, non-negative output and accepted-output-plus-scrap reconciliation.


## KPI methodology

Yield and scrap use aggregated mass totals. Weighted yield avoids giving a small batch and a large batch equal influence.


## Line scorecard

Groups by line and reports batch count, input, accepted output, scrap, average defects, weighted yield and scrap percentage.


## SQL design

Queries use GROUP BY, SUM, AVG and NULLIF to answer production and quality questions.


## Dashboard filters

Streamlit filters allow selection of line, material grade and shift. KPI cards and charts update for selected records.


## Visualisations

The dashboard compares yield by line and plots accepted output and scrap over time.


## Testing

Automated tests cover yield, scrap, aggregate KPIs and line grouping. Extend with malformed-data and validation tests.
