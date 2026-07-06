import shapefile
import json
from shapely.geometry import shape, Polygon

# Read the shapefile
sf = shapefile.Reader("world_countries")

# Initialize the GeoJSON data structure
geojson_data = {
    "type": "FeatureCollection",
    "name": "world_countries",
    "crs": {
        "type": "name",
        "properties": {
            "name": "urn:ogc:def:crs:OGC:1.3:CRS84"
        }
    },
    "features": []
}

# Iterate through the records and shapes in the shapefile
for i, record in enumerate(sf.records()):
    shape_data = sf.shape(i)
    geometry = shape(shape_data)
    feature = {
        "type": "Feature",
        "properties": {
            "id": record[0],
            "name": record[1]
        },
        "geometry": {
            "type": "Polygon",
            "coordinates": [geometry.exterior.coords]
        }
    }
    geojson_data["features"].append(feature)

# Write the GeoJSON data to a file
with open("world_countries.geojson", "w") as f:
    json.dump(geojson_data, f, indent=4)