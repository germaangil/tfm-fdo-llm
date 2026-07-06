import geopandas as gpd
import pandas as pd

# Read input shapefile
world_countries = gpd.read_file("world_countries.shp")

# Convert to GeoJSON
world_countries.to_file("world_countries.geojson", driver="GeoJSON")