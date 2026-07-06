import xarray as xr

# Read the input data from the first file
input_data = xr.open_dataset('noaa_air_grid.nc')

# Transform the input data to the expected output format
output_data = input_data.rename({'air': 'data'}).to_zarr('noaa_air_cube.zarr')