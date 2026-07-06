import geopandas as gpd
import json
from shapely.geometry import Polygon

# Read input shapefile
world_countries = gpd.read_file("world_countries.shp")

# Convert to GeoJSON
world_countries_geojson = world_countries.to_json(orient='records')

# Write GeoJSON to file
with open("world_countries.geojson", "w") as f:
    f.write(world_countries_geojson)