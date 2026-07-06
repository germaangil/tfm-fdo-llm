import shapefile
import json
import os

# Read the shapefile
sf = shapefile.Reader("world_countries")

# Extract the data and create the GeoJSON structure
data = []
for record in sf.records():
    feature = {
        "type": "Feature",
        "properties": {
            "id": record[0],
            "name": record[1]
        },
        "geometry": {
            "type": "Polygon",
            "coordinates": [record[2]]
        }
    }
    data.append(feature)

# Create the FeatureCollection
output = {
    "type": "FeatureCollection",
    "name": "world_countries",
    "crs": {
        "type": "name",
        "properties": {
            "name": "urn:ogc:def:crs:OGC:1.3:CRS84"
        }
    },
    "features": data
}

# Write the GeoJSON file
with open("world_countries.geojson", "w") as f:
    json.dump(output, f, indent=4)

# FAIR metadata for the input files
input_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier (PID)": "https://github.com/johan/world.geo.json",
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 2 (INPUT) - format_conversion",
    "description": "Load the ESRI Shapefile containing official world country boundaries and export it into a standard GeoJSON file.",
    "creator": "German (UPM)",
    "keywords": ["FAIR Digital Objects", "Research Object", "LLM Benchmark", "Code Generation", "geospatial_vector", "format_conversion"],
    "scientific context": "geospatial_vector / format_conversion",
    "domain metadata": {"crs": "EPSG:4326"},
    "file": {
        "world_countries.shp": {
            "encodingFormat": "application/octet-stream",
            "contentSize": sf.fileSize
        },
        "world_countries.shx": {
            "encodingFormat": "application/octet-stream",
            "contentSize": sf.shapesize
        },
        "world_countries.dbf": {
            "encodingFormat": "application/octet-stream",
            "contentSize": sf.recordCount * sf.shapeType.record_size
        },
        "world_countries.prj": {
            "encodingFormat": "application/octet-stream",
            "contentSize": sf.prjsize