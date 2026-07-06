import xarray as xr
import dask
import os

# Read the input file
input_file = 'noaa_air_grid.nc'
ds = xr.open_dataset(input_file)

# Change the file extension to .zarr
output_file = 'noaa_air_cube.zarr'
os.rename(input_file, output_file)

# Write the output file
ds.to_zarr(output_file)