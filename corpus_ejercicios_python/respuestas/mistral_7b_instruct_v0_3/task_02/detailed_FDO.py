import fiona
import shapely
from shapely.geometry import shape
import geojson

# Read the shapefile
with fiona.open('world_countries.shp', 'r') as src:
    world_countries = list(src)

# Extract the features and their geometries
features = [feature['geometry'] for feature in world_countries]

# Create a new GeoJSON object
geojson_obj = {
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

# Iterate through the features and add them to the GeoJSON object
for feature in features:
    geojson_obj['features'].append({
        "type": "Feature",
        "properties": {
            "id": world_countries[world_countries.index(feature)]['properties']['id'],
            "name": world_countries[world_countries.index(feature)]['properties']['name']
        },
        "geometry": shape(feature.exterior.coords)
    })

# Write the GeoJSON output file
with open('world_countries.geojson', 'w') as outfile:
    json.dump(geojson_obj, outfile)