import xarray as xr
import dask

# Read the input .nc file
data = xr.open_dataset('noaa_air_grid.nc')

# Convert the data to a dask.array for efficient handling of large datasets
data['air'] = dask.array(data['air'])

# Write the output .zarr file
data.to_zarr('noaa_air_cube.zarr')