import xarray as xr
import zarr
import datetime

# Read input NetCDF file
data = xr.open_dataset('noaa_air_grid.nc')

# Convert to Zarr dataset
zarr_ds = data.to_zarr('noaa_air_cube.zarr', mode='w', engine='zarr')

# Preserve attributes and dimensions
zarr_ds.attrs = data.attrs
zarr_ds.coords = data.coords

# Ensure data variables are dask arrays
for var in zarr_ds.data_vars:
    zarr_ds[var].compute()