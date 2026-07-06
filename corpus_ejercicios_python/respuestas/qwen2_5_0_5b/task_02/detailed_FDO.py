import pandas as pd
import numpy as np
from shapely.geometry import Polygon
import os

def load_and_convert_data(input_files):
    """
    Loads and converts various shapefiles to GeoJSON format.
    
    :param input_files: List of input file paths
    :return: GeoJSON formatted DataFrame
    """
    # Initialize empty lists to store shapes
    polygons = []
    geometries = []

    # Iterate over input files
    for file in input_files:
        with open(file, 'r') as f:
            lines = f.readlines()
        
        # Parse each line to extract polygon information
        for i, line in enumerate(lines[1:]):
            if line.startswith('POLYGON'):
                polygon = Polygon([tuple(map(float, line.split(',')))])
                polygons.append(polygon)
            elif line.strip() == '':
                continue
            else:
                geometry = Polygon.from_wkt(line.strip())
                geometries.append(geometry)
                
    # Convert polygons to GeoJSON
    geojson_data = {'type': 'FeatureCollection', 'name': 'world_countries', 'crs': {'type': 'name', 'properties': {'name': 'urn:ogc:def:crs:OGC:1.3:CRS84'}}, 'features': [{'type': 'Feature', 'properties': {}, 'geometry': {}}]}
    for polygon in polygons:
        geojson_data['features'].append({'type': 'Feature', 'properties': {}, 'geometry': {'type': 'Polygon', 'coordinates': [[polygon.exterior.coords]]}})
    
    return pd.DataFrame(geojson_data)

# Define input and output file paths
input_files = ['world_countries.shp', 'world_countries.shx', 'world_countries.dbf', 'world_countries.prj', 'world_countries.cpg']
output_file = 'world_countries.geojson'

# Load and convert data
df = load_and_convert_data(input_files)
df.to_csv(output_file, index=False)

print(f"GeoJSON file saved as {output_file}")