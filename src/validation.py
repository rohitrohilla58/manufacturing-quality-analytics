import pandas as pd
from src.config import REQUIRED_COLUMNS,NUMERIC_COLUMNS
def validate_data(df):
    missing=sorted(set(REQUIRED_COLUMNS)-set(df.columns))
    if missing: raise ValueError(f"Missing required columns: {missing}")
    if df.empty: raise ValueError("Dataset is empty")
    if df[REQUIRED_COLUMNS].isnull().any().any(): raise ValueError("Required columns contain null values")
    for c in NUMERIC_COLUMNS:
        if not pd.api.types.is_numeric_dtype(df[c]): raise TypeError(f"{c} must be numeric")
    if (df.input_tons<=0).any(): raise ValueError("input_tons must be positive")
    if (df[["good_output_tons","scrap_tons"]]<0).any().any(): raise ValueError("Output and scrap cannot be negative")
    if ((df.good_output_tons+df.scrap_tons-df.input_tons).abs()>.03).any(): raise ValueError("Mass balance does not reconcile within 0.03 tons")
