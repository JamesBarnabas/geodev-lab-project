## Summary of this week's Code. 
# What succeeded: 
- The batch processing worked, I had about 5 files in the folder, which are lokoja_rivers layers, lokoja_roads layer, lokoja_settlments layers, lokoja_wards layer, and a name folder. 
# What broke 
- I copied a .csv file into the input folder and renamed its extension to .gpkg (name.gpkg) to simulate a file with the wrong format disguised as a Geopackage. gpd.read_file() expects a valid spatial format rather than plain CSV text, reading name.gpkg failed.

# The log recorded
- ERROR Failed on name.gpkg: 'data\raw\lokoja_layers\name.gpkg' not recognized as being in a supported file format.; It might help to specify the correct driver explicitly by prefixing the file path with '<DRIVER>:', e.g. 'CSV:path'. 

- The other four Lokoja layers (lokoja_rivers.gpkg, lokoja_roads.gpkg, lokoja_settlements.gpkg, and lokoja_wards.gpkg) still processed normally, and the run finished all 5 files in 3.0 seconds.