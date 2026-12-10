import argparse
from pathlib import Path
import numpy as np,pandas as pd
def generate_data(rows=1200,seed=42):
    r=np.random.default_rng(seed); t=r.normal(1540,28,rows); p=r.normal(6.5,.65,rows); v=r.normal(2.4,.35,rows)
    inp=r.uniform(8,24,rows); rate=np.clip(.018+.006*np.abs(t-1540)/30+.005*np.abs(p-6.5)/.8+.008*np.abs(v-2.4)/.45,.005,.12)
    scrap=inp*rate*r.uniform(.65,1.25,rows)
    return pd.DataFrame({"date":r.choice(pd.date_range("2025-01-01",periods=180),rows),
    "production_line":r.choice(["Line A","Line B","Line C"],rows),"shift":r.choice(["Morning","Evening","Night"],rows),
    "alloy_grade":r.choice(["Mild Steel","Stainless Steel","High Carbon Steel"],rows),
    "temperature_c":t.round(1),"pressure_bar":p.round(2),"line_speed_m_min":v.round(2),
    "operator_experience_years":r.integers(1,16,rows),"input_tons":inp.round(2),
    "good_output_tons":(inp-scrap).round(2),"scrap_tons":scrap.round(2),
    "defect_count_per_1000_units":r.poisson(rate*1000),
    "primary_defect_type":r.choice(["Surface Defect","Dimensional","Inclusion","Crack","No Major Defect"],rows)}).sort_values("date").reset_index(drop=True)
def main():
    a=argparse.ArgumentParser(); a.add_argument("--rows",type=int,default=1200); a.add_argument("--seed",type=int,default=42)
    a.add_argument("--output",default="data/production_quality.csv"); x=a.parse_args()
    p=Path(x.output); p.parent.mkdir(parents=True,exist_ok=True); generate_data(x.rows,x.seed).to_csv(p,index=False)
if __name__=="__main__": main()
