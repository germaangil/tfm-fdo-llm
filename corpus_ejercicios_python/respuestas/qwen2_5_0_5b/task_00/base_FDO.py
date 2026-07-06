import xarray as xr
from zarr import load_zarr

# Load the input dataset
input_dataset = xr.open_dataset('noaa_air_grid.nc')

# Create a new Zarr dataset to hold the transformed data
output_dataset = xr.Dataset()

# Iterate over each time step, latitude, longitude pair
for time_step in range(input_dataset.time.shape[0]):
    for lat in range(input_dataset.lat.shape[0]):
        for lon in range(input_dataset.lon.shape[0]):
            # Transform the data using the provided function
            transformed_data = transform_function(input_dataset, time_step, lat, lon)

            # Append the transformed data to the output dataset
            output_dataset['time'] = [time_step]
            output_dataset['lat'] = [lat]
            output_dataset['lon'] = [lon]
            output_dataset['air'] = [transformed_data]

# Save the output dataset to a Zarr file
output_dataset.to_zarr('noaa_air_cube.zarr')