"""Clip every GeoPackage layer in a folder to the Lokoja boundary.

Run from the root of your repository:
uv run month-03/week-13/my_batch.py
"""


import logging
import time
from pathlib import Path
import geopandas as gpd
import pandas as pd

INPUT_FOLDER = Path("data/raw/lokoja_layers")
BOUNDARY_FILE = INPUT_FOLDER / "lokoja_boundary.gpkg"
OUTPUT_FOLDER = Path ("data/raw/lokoja_clipped")
SUMMARY_FILE = Path("month-03/week-13/my_summary.csv")
LOG_FILE = Path ("month-03/week-13/my_run.log")
WORKING_CRS = "EPSG:32632"
OVERWRITE = True

logging.basicConfig (
    level = logging.INFO, 
    format = "%(asctime)s %(levelname)s %(message)s",
    handlers = [logging.FileHandler(LOG_FILE), logging.StreamHandler()],
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)

""" This function reads a map layer, check it is usable, align the """
def clip_layer (layer_path:Path, boundary: gpd.GeoDataFrame) -> gpd.GeoDataFrame: 
    gdf = gpd.read_file(layer_path)
    if gdf.empty: 
        raise ValueError(f"Layer '{layer_path.name}' has 0 features and cannot be clipped.")

    if gdf.geometry is None:
        raise ValueError (f"Layer '{layer_path.name}' has no geometry column.")
    gdf_proj = gdf.to_crs(WORKING_CRS)
    boundary_proj = boundary.to_crs(WORKING_CRS)
    clipped_layer = gpd.clip(gdf_proj, boundary_proj)
    return clipped_layer

def process_one (layer_path: Path, boundary: gpd.GeoDataFrame) -> dict:
    out_path = OUTPUT_FOLDER / f"{layer_path.stem}_clipped.gpkg"
    if out_path.exists () and not OVERWRITE: 
        logging.info("Skipping %s, output already exists", layer_path.name)
        return {"file": layer_path.name, "status": "skipped", "features":None}
    clipped = clip_layer (layer_path, boundary)
    clipped.to_file(out_path, layer = "clipped")
    logging.info("Clipped %s: %d features", layer_path.name, len(clipped))
    return {"file": layer_path.name, "status": "done", "features": len(clipped)}

def main():
    start = time.perf_counter()
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok =True)

    if not BOUNDARY_FILE.exists():
        raise FileNotFoundError (f"Boundary file not found: {BOUNDARY_FILE}")
    boundary = gpd.read_file(BOUNDARY_FILE).to_crs(WORKING_CRS)
    results = []

    layer_files = sorted(INPUT_FOLDER.glob("*.gpkg"))
    for layer_path in layer_files: 
        if layer_path.resolve() == BOUNDARY_FILE.resolve():
            logging.info("Skipping boundary file itself: %s", layer_path.name)
            continue
        try: 
            results.append(process_one(layer_path, boundary))
        except Exception as error:
            logging.error("Failed on %s: %s", layer_path.name, error)
            results.append({
                "file" : layer_path.name,
                "status": "failed",
                "features": None,
            })
    summary = pd.DataFrame(results)               
    if not summary.empty:
        summary["features"] = summary["features"].astype("Int64")
    summary.to_csv(SUMMARY_FILE, index=False)

    elapsed = time.perf_counter() - start 
    logging.info("Finished %d files in %.1f seconds", len(results), elapsed)
    print (summary)

if __name__ == "__main__":
    main()