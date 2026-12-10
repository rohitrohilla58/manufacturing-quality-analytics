from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEFAULT_DATA_PATH=ROOT/"data"/"production_quality.csv"
REQUIRED_COLUMNS=["date","production_line","shift","alloy_grade","temperature_c","pressure_bar","line_speed_m_min","operator_experience_years","input_tons","good_output_tons","scrap_tons","defect_count_per_1000_units","primary_defect_type"]
NUMERIC_COLUMNS=["temperature_c","pressure_bar","line_speed_m_min","operator_experience_years","input_tons","good_output_tons","scrap_tons","defect_count_per_1000_units"]
