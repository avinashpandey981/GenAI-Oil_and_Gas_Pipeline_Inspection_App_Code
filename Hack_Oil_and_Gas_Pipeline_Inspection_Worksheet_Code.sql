CREATE TABLE IF NOT EXISTS HACKATHON.PUBLIC.DRONE_INSPECTION_RESULTS (
    RELATIVE_PATH STRING,
    LATITUDE FLOAT,
    LONGITUDE FLOAT,
    VEGETATION_LEVEL STRING,
    TERRAIN_STABILITY STRING,
    CORROSION_EXPOSURE STRING,
    ROW_VIOLATION STRING,
    WATER_LOGGING STRING
);


WITH drone_pictures AS (
  SELECT  
    relative_path,
    TO_FILE(file_url) AS img
  FROM DIRECTORY(@HACKATHON.PUBLIC.DRONE_IMAGES)
),

ai_latlong AS (
SELECT 
  relative_path,
  REGEXP_SUBSTR(ai_output, 'Latitude:\\s*(-?\\d+\\.?\\d*)', 1, 1, 'e', 1)::FLOAT AS latitude,
  REGEXP_SUBSTR(ai_output, 'Longitude:\\s*(-?\\d+\\.?\\d*)', 1, 1, 'e', 1)::FLOAT AS longitude
FROM (
  SELECT 
    relative_path,
    AI_COMPLETE(
      'claude-3-5-sonnet',
      'Please extract the latitude and longitude values shown in this image. \
Make sure to preserve the correct negative sign (minus) if present — especially for southern latitudes or western longitudes. \
Return the result in exactly this format: \
Latitude: <numeric_value> \
Longitude: <numeric_value> \
Do not include any extra characters or explanation. Only return values in this exact layout.',
      img
    ) AS ai_output
    FROM drone_pictures
  )
),

vegetation AS (
  SELECT 
    relative_path,
    AI_CLASSIFY(
      PROMPT('Please help me classify the vegetation encroachment within this image {0}', img),
      ['low', 'Sparse', 'Dense']
    ):labels AS vegetation_level
  FROM drone_pictures
),

terrain AS (
  SELECT 
    relative_path,
    AI_CLASSIFY(
      PROMPT('Is there any evidence of terrain instability, such as loose soil, landslide-prone slopes, or debris blocking within this image {0}', img),
      ['Stable', 'Moderate Risk', 'High Risk']
    ):labels AS terrain_stability
  FROM drone_pictures
),

corrosion AS (
  SELECT 
    relative_path,
    AI_CLASSIFY(
      PROMPT(
        'Carefully examine this image ({0}). Is any part of the pipeline actually visible in the image due to soil erosion, construction, or damage? \
If no pipeline is visible, classify it as "Covered". \
If pipeline is visible above ground or due to exposure, classify as "Exposed". \
If rust-like colors or corrosion signs are visible on the pipeline surface, classify as "Rust Indicators Present".',
        img
      ),
      ['Covered', 'Exposed', 'Rust Indicators Present']
    ):labels AS corrosion_exposure
  FROM drone_pictures
),

row_violation AS (
  SELECT 
    relative_path,
    AI_CLASSIFY(
      PROMPT('Are there any human-made structures or encroachments within the designated right-of-way (RoW) buffer within this image {0}', img),
      ['Clear', 'Fence', 'Shed', 'Other']
    ):labels AS row_violation
  FROM drone_pictures
),

water_logging AS (
  SELECT 
    relative_path,
    AI_CLASSIFY(
      PROMPT('Are there visible signs of water pooling, flooding, or erosion near the pipeline area within this image {0}', img),
      ['Dry', 'Damp', 'Standing Water', 'Erosion Visible']
    ):labels AS water_logging
  FROM drone_pictures
)

SELECT 
  f.relative_path,
  l.latitude,
  l.longitude,
  REGEXP_SUBSTR(v.vegetation_level, '"(.*?)"', 1, 1, 'e', 1) AS vegetation_level,
  REGEXP_SUBSTR(t.terrain_stability, '"(.*?)"', 1, 1, 'e', 1) AS terrain_stability,
  REGEXP_SUBSTR(c.corrosion_exposure, '"(.*?)"', 1, 1, 'e', 1) AS corrosion_exposure,
  REGEXP_SUBSTR(r.row_violation, '"(.*?)"', 1, 1, 'e', 1) AS row_violation,
  REGEXP_SUBSTR(w.water_logging, '"(.*?)"', 1, 1, 'e', 1) AS water_logging
FROM drone_pictures f
LEFT JOIN ai_latlong l ON f.relative_path = l.relative_path
LEFT JOIN vegetation v ON f.relative_path = v.relative_path
LEFT JOIN terrain t ON f.relative_path = t.relative_path
LEFT JOIN corrosion c ON f.relative_path = c.relative_path
LEFT JOIN row_violation r ON f.relative_path = r.relative_path
LEFT JOIN water_logging w ON f.relative_path = w.relative_path;



INSERT INTO HACKATHON.PUBLIC.DRONE_INSPECTION_RESULTS (
  RELATIVE_PATH, LATITUDE, LONGITUDE,
  VEGETATION_LEVEL, TERRAIN_STABILITY,
  CORROSION_EXPOSURE, ROW_VIOLATION, WATER_LOGGING
)
SELECT * FROM TABLE(RESULT_SCAN(LAST_QUERY_ID()));

-- truncate table HACKATHON.PUBLIC.DRONE_INSPECTION_RESULTS;

select * from HACKATHON.PUBLIC.DRONE_INSPECTION_RESULTS;


WITH food_pictures AS (
  SELECT
      TO_FILE(file_url) AS img
  FROM DIRECTORY(@HACKATHON.PUBLIC.DRONE_IMAGES)
)
SELECT 
  AI_FILTER(
    PROMPT(
      'Based on visual inspection of this image ({0}), does it show signs of an oil pipeline (e.g., above-ground pipe, pump jacks, oil stains) \
or gas pipeline (e.g., compressor station, valve sets, pressure signage)? Return TRUE if this is a gas pipeline.',
      img
    )
  ) AS is_gas_pipeline
FROM food_pictures;



WITH classification_summary AS (
  SELECT
    CONCAT(
      'Image ', relative_path, ': ',
      'Vegetation is ', vegetation_level, ', ',
      'Terrain is ', terrain_stability, ', ',
      'Corrosion state is ', corrosion_exposure, ', ',
      'RoW status is ', row_violation, ', ',
      'Water logging is ', water_logging
    ) AS summary_text
  FROM HACKATHON.PUBLIC.DRONE_INSPECTION_RESULTS
)
SELECT AI_SUMMARIZE_AGG(summary_text)
FROM classification_summary;


