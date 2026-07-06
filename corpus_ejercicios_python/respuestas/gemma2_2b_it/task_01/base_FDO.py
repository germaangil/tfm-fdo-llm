import xarray as xr
from netCDF4 import Dataset
import rasterio
import os
import pandas as pd
from datetime import datetime

def convert_netcdf_to_tiff(input_file, output_file):
    """Converts a NetCDF file to a GeoTIFF file.

    Args:
        input_file (str): Path to the input NetCDF file.
        output_file (str): Path to the output GeoTIFF file.
    """

    # Read the NetCDF file
    ds = xr.open_dataset(input_file)

    # Extract the 'air' variable
    air = ds['air']

    # Convert the data to a GeoTIFF format
    with rasterio.open(output_file, 'w', driver='GTiff', 
                       height=air.shape[0], width=air.shape[1], 
                       count=1, dtype=air.dtype, 
                       crs="EPSG:4326") as dst:
        dst.write(air.values, 1)

if __name__ == "__main__":
    input_file = "noaa_raster.nc"
    output_file = "noaa_raster_output.tif"
    convert_netcdf_to_tiff(input_file, output_file)