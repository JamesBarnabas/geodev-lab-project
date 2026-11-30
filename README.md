# geodev-lab-project

Which built-up areas of Lokoja LGA are repeatedly affected by flooding,
and how many buildings, people and critical infrastructure are
potentially exposed?

A geospatial flood monitoring and exposure assessment project for
Lokoja LGA, Kogi State, Nigeria, using satellite imagery, elevation,
rainfall, population and OpenStreetMap data.

Built over twelve months with GeoDev Lab Africa, Cohort One.
See project-brief.md for the full brief.


# WEEK 1 

- project-brief.md 

# WEEK 2
- data-notes.md — Week 2

# WEEK 3
- data-preparation.md — Week 3

# WEEK 4

MONTH 1 SUMMARY

## Month 2: Create and set up the development environment and early Python
# Week 5: set up Python, VS Code and the terminal. hello.py runs. 
# WEEK 6
- set up the project with uv and added pandas.
- check.py prints the pandas version 
# Week 7

- Learnt about functions, variables, and loops with the code in analyse.py
- Leant how to read CSV file using python code, generated a CSV file with the title wards.csv
- The code converts each area and classified the ward into large or small. 

# Week 8
- Inspect_data.py summarizes area in two different columns in my_data.csv which is a data for amenities gotten from OSM.
- Learnt how to additionally read CSV file, check and catch for issues like no data, None or Valuetype Error.
- The code runs and gives the summary statistics of two different area columns.

  # Week 9
  ### Month 2 reflection
  - For this month I understood that programs should be broken down into functions, with each function performing specific task, this allows to help me trace errors, edit codes, and for readability.
  - I also understood how to read files correctly, how to check for null values and additionally, what how to write functions.
  - Currently, the whole idea is still fuzzy, because I'm not sure I can write all the codes from head, but at least i know where to start from, how to use uv, how to arrange my vs code using terminals, and how to properly organize my codes. With time and more practice, I will understand more of what needs to be done.
  - I was able to read my amenity shapefile, it shows me the area of the amenities, the maximum area of the amenities in my study area  which is about 20567 sq.km, and the minimum being 36.0, with a count of 29 amenities recorded in the dataset. The amenities includes hospital, schools, bank, pharmacy, and few others. Although not complete, based on the Open street Map data, but it allowed me to see what is existing, and I have a knowledge of my amenities data right now. 

## Month 3: Geospatial Python and automation 
# Week 10: Set up Geopandas and automation
- Loaded Geopandas successfully and checked.
- Learnt how to import geopackages, csv using geopandas and pandas. 
- uv and git installed successfully
- joined and mapped my ward layer and settlement layer using python code. 
- Learnt how to commit to my github from my vscode.

# Week 11: CRS AND SPATIAL OPERATIONS
- Reprojected my layers to 32632 - Projected coordinate system. which is the ideal CRS for Lokoja
- Analysed settlements that fall in within each word using sjoin and groupby operations. Which shows how many settlement were within the boundary of each word.
- Used merge and total count to note if all the settlements fall within the wards boundaries, and used it to get more information about my data. (There were two settlments outside of the ward boundary)
- Measured the distance of each settlements to the nearest rivers using the nearest operator in geopandas.
- Created a png map that shows the nearest settlements by colour coding it.
- Exported a layer to the processed folder (nearest_settlements_to_rivers.gpkg). 

# WEEK 12: 
- Imported my rasters 
- Calculated NDVI index for my study area
- Summarized it per ward. 
 
 # WEEK 13: 
 - my batch_py is a function that I created to clip all the layers in my folder to the Lokoja boundary. 
 - The folders include, settlment data, wards data, rivers, and also roads. 
 - Batch Processing - my_batch.py clips Geopackage layers ina folder to the Lokoja boundary for every file in a folder and logs each run. 
