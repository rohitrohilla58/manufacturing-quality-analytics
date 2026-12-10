SELECT COUNT(*) batches,SUM(input_tons) input_tons,SUM(good_output_tons) accepted_tons,SUM(scrap_tons) scrap_tons,
ROUND(100.0*SUM(good_output_tons)/NULLIF(SUM(input_tons),0),2) yield_pct FROM production_quality;
SELECT production_line,ROUND(100.0*SUM(good_output_tons)/NULLIF(SUM(input_tons),0),2) yield_pct,
ROUND(100.0*SUM(scrap_tons)/NULLIF(SUM(input_tons),0),2) scrap_pct,
AVG(defect_count_per_1000_units) avg_defects FROM production_quality GROUP BY production_line;
SELECT shift,alloy_grade,AVG(defect_count_per_1000_units) avg_defects FROM production_quality GROUP BY shift,alloy_grade;
