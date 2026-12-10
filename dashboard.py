import matplotlib.pyplot as plt
import streamlit as st
from src.analysis import load_data
from src.metrics import kpi_summary,line_performance
st.set_page_config(page_title="Manufacturing Quality Analytics",page_icon="🏭",layout="wide")
st.title("Manufacturing Quality & Production Analytics")
st.caption("Portfolio dashboard by Rohit Rohilla | Synthetic data.")
df=load_data()
with st.sidebar:
 lines=st.multiselect("Production line",sorted(df.production_line.unique()),default=sorted(df.production_line.unique()))
 grades=st.multiselect("Material grade",sorted(df.alloy_grade.unique()),default=sorted(df.alloy_grade.unique()))
 shifts=st.multiselect("Shift",sorted(df["shift"].unique()),default=sorted(df["shift"].unique()))
d=df[df.production_line.isin(lines)&df.alloy_grade.isin(grades)&df["shift"].isin(shifts)]
if d.empty: st.warning("No matching records."); st.stop()
k=kpi_summary(d); cs=st.columns(4)
for c,l,key in zip(cs,["Input tons","Accepted tons","Yield %","Scrap %"],["input_tons","good_output_tons","yield_pct","scrap_pct"]): c.metric(l,k[key])
p=line_performance(d); f,a=plt.subplots(); a.bar(p.production_line,p.yield_pct); a.set_ylabel("Yield (%)"); st.pyplot(f)
daily=d.groupby("date")[["good_output_tons","scrap_tons"]].sum(); f,a=plt.subplots()
a.plot(daily.index,daily.good_output_tons,label="Accepted"); a.plot(daily.index,daily.scrap_tons,label="Scrap"); a.legend(); st.pyplot(f)
st.dataframe(p.round(2),use_container_width=True)
st.download_button("Download filtered CSV",d.to_csv(index=False).encode(),"filtered.csv","text/csv")
