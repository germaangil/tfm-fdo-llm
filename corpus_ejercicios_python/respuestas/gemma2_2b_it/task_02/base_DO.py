import geopandas as gpd

def transform_shapefile(input_file, output_file):
  """
  Reads a shapefile, transforms it into GeoJSON, and writes the output to a file.

  Args:
    input_file: Path to the input shapefile.
    output_file: Path to the output GeoJSON file.
  """

  # Read the shapefile
  gdf = gpd.read_file(input_file)

  # Convert the shapefile to GeoJSON
  gdf.to_file(output_file, driver='GeoJSON')

# Example usage
input_file = "world_countries.shp"
output_file = "world_countries.geojson"
transform_shapefile(input_file, output_file)