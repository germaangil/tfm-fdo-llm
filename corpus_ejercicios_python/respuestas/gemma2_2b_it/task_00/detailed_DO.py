import xarray as xr
import numpy as np

# Load input data
noaa_air = xr.open_dataset('noaa_air_grid.nc')

# Create output dataset
noaa_air_cube = xr.Dataset(
    {
        'air': (('time', 'lat', 'lon'), noaa_air.air.values),
    },
    coords={'time': noaa_air.time, 'lat': noaa_air.lat, 'lon': noaa_air.lon}
)

# Save output data
noaa_air_cube.to_zarr('noaa_air_cube.zarr')