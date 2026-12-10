import pandas as pd
from src.metrics import add_derived_metrics,kpi_summary,line_performance
def sample():
 return pd.DataFrame({"date":pd.to_datetime(["2025-01-01","2025-01-02"]),"production_line":["A","B"],
 "input_tons":[10.,20.],"good_output_tons":[9.5,19.],"scrap_tons":[.5,1.],"defect_count_per_1000_units":[10,20]})
def test_yield_scrap():
 d=add_derived_metrics(sample()); assert round(d.loc[0,"yield_pct"],2)==95 and round(d.loc[0,"scrap_pct"],2)==5
def test_weighted_kpis():
 k=kpi_summary(sample()); assert k["input_tons"]==30 and k["yield_pct"]==95
def test_line_groups(): assert set(line_performance(sample()).production_line)=={"A","B"}
