import pandas as pd
from src.config import DEFAULT_DATA_PATH
from src.validation import validate_data
from src.metrics import add_derived_metrics,kpi_summary,line_performance
def load_data(path=DEFAULT_DATA_PATH):
    d=pd.read_csv(path,parse_dates=["date"]); validate_data(d); return add_derived_metrics(d)
def main():
    d=load_data(); print(kpi_summary(d)); print(line_performance(d).round(2).to_string(index=False))
if __name__=="__main__": main()
