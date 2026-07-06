import xarray as xr

# Load the input dataset
input_dataset = xr.open_dataset('noaa_raster.nc')

# Create a new dataset to store the output
output_dataset = xr.Dataset()

# Loop through the input dataset and create a new variable in the output dataset
for lat, lon in zip(input_dataset['lat'], input_dataset['lon']):
    # Assuming the first row of the input dataset contains the coordinates
    output_dataset['air'][lat, lon] = input_dataset['air'].values[0]

# Save the output dataset to a new file
output_dataset.to_netcdf('noaa_raster_output.tif')