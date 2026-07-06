import geopandas as gpd
import json

def convert_shapefile_to_geojson(input_file, output_file):
    """Converts a shapefile to GeoJSON.

    Args:
        input_file (str): Path to the input shapefile.
        output_file (str): Path to the output GeoJSON file.
    """

    # Read the shapefile into a GeoDataFrame
    gdf = gpd.read_file(input_file)

    # Convert the GeoDataFrame to GeoJSON
    gdf.to_json(output_file, orient='records')

# Example usage
input_file = "world_countries.shp"
output_file = "world_countries.geojson"
convert_shapefile_to_geojson(input_file, output_file)