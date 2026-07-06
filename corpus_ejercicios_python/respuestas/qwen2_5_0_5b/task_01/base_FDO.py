import xarray as xr
import numpy as np
from netCDF4 import Dataset
import os

def transform_input_to_output(input_file):
    """
    Transforms an input NetCDF file to a GeoTIFF file with specified dimensions,
    CRS, and bounds.

    Parameters:
    - input_file (str): The path to the input NetCDF file.

    Returns:
    - None
    """
    # Load the input NetCDF file
    ds = xr.open_dataset(input_file)
    
    # Define the output file name
    output_file = f"noaa_raster_output_{input_file.split('/')[-1].split('.')[0]}_transformed.tif"
    
    # Open the output file for writing
    with Dataset(output_file, 'w', format='GTiff') as out_ds:
        # Set the dimensions of the output file
        out_ds['dimensions'] = {'y': ds.lat.size, 'x': ds.lon.size}
        
        # Set the CRS of the output file
        out_ds['crs'] = {'proj': 'EPSG:4326'}
        
        # Set the bounds of the output file
        out_ds['bounds'] = [ds.lat.min(), ds.lat.max(), ds.lon.min(), ds.lon.max()]
        
        # Write the data to the output file
        out_ds['data'] = ds.air.values
    
    print(f"Output file {output_file} has been created.")

# Example usage
transform_input_to_output('noaa_raster.nc')