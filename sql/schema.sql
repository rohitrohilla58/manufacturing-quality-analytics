CREATE TABLE IF NOT EXISTS production_quality (
 date DATE NOT NULL, production_line VARCHAR(30) NOT NULL, shift VARCHAR(20) NOT NULL,
 alloy_grade VARCHAR(60) NOT NULL, temperature_c NUMERIC(8,2) NOT NULL,
 pressure_bar NUMERIC(8,3) NOT NULL, line_speed_m_min NUMERIC(8,3) NOT NULL,
 operator_experience_years INTEGER NOT NULL, input_tons NUMERIC(10,2) NOT NULL CHECK(input_tons>0),
 good_output_tons NUMERIC(10,2) NOT NULL CHECK(good_output_tons>=0),
 scrap_tons NUMERIC(10,2) NOT NULL CHECK(scrap_tons>=0),
 defect_count_per_1000_units INTEGER NOT NULL CHECK(defect_count_per_1000_units>=0),
 primary_defect_type VARCHAR(60) NOT NULL,
 CHECK(ABS((good_output_tons+scrap_tons)-input_tons)<=0.03));
