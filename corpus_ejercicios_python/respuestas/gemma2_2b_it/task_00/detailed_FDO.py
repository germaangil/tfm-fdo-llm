import xarray as xr
import zarr

# Load the input NetCDF file
noaa_air_grid = xr.open_dataset('noaa_air_grid.nc')

# Create a Zarr dataset
noaa_air_cube = zarr.open('noaa_air_cube.zarr', mode='w')

# Write the data to the Zarr dataset
noaa_air_cube.create_dataset(
    noaa_air_grid.data.values,
    attrs=noaa_air_grid.attrs,
    chunks=(noaa_air_grid.dims['time'], noaa_air_grid.dims['lat'], noaa_air_grid.dims['lon']),
)

# Close the Zarr dataset
noaa_air_cube.close()