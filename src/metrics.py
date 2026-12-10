def add_derived_metrics(df):
    x=df.copy(); x["yield_pct"]=100*x.good_output_tons/x.input_tons
    x["scrap_pct"]=100*x.scrap_tons/x.input_tons; return x
def kpi_summary(df):
    i=float(df.input_tons.sum()); g=float(df.good_output_tons.sum()); s=float(df.scrap_tons.sum())
    return {"batches":len(df),"input_tons":round(i,2),"good_output_tons":round(g,2),"scrap_tons":round(s,2),
    "yield_pct":round(100*g/i,2) if i else 0,"scrap_pct":round(100*s/i,2) if i else 0,
    "avg_defects_per_1000":round(float(df.defect_count_per_1000_units.mean()),2)}
def line_performance(df):
    x=df.groupby("production_line",as_index=False).agg(batches=("date","count"),input_tons=("input_tons","sum"),
    good_output_tons=("good_output_tons","sum"),scrap_tons=("scrap_tons","sum"),avg_defects=("defect_count_per_1000_units","mean"))
    x["yield_pct"]=100*x.good_output_tons/x.input_tons; x["scrap_pct"]=100*x.scrap_tons/x.input_tons
    return x.sort_values("yield_pct",ascending=False)
