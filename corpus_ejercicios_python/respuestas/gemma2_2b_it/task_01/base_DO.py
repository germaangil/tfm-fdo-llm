import xarray as xr
import rasterio
import numpy as np

def transform_data(input_file, output_file):
  """
  Reads input data from a netCDF file, transforms it, and writes the output to a GeoTIFF file.

  Args:
    input_file: Path to the input netCDF file.
    output_file: Path to the output GeoTIFF file.
  """

  # Read the input netCDF file
  ds = xr.open_dataset(input_file)

  # Extract relevant data
  lat = ds.lat.values
  lon = ds.lon.values
  air = ds.air.values

  # Convert data to GeoTIFF format
  with rasterio.open(output_file, 'w', driver='GTiff', 
                     height=4, width=4, count=1, 
                     dtype=np.float32, 
                     crs="EPSG:4326", 
                     transform=None, 
                     nodata=None) as dst:
    dst.write(air, 1)

  print(f"Data transformed and written to {output_file}")

# Example usage
input_file = "noaa_raster.nc"
output_file = "noaa_raster_output.tif"
transform_data(input_file, output_file)