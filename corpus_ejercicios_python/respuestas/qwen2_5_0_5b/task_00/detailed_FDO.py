import xarray as xr
from zarr import load_zarr

# Load the input dataset
input_dataset = xr.open_dataset('noaa_air_grid.nc')

# Create a new Zarr dataset to hold the output
output_dataset = xr.Dataset()

# Iterate over the dimensions of the input dataset
for dim in input_dataset.dims:
    # Get the value at the current dimension
    value = input_dataset.get(dim)
    
    # If the value is not None, create a new variable in the output dataset
    if value is not None:
        output_variable = f'output_{dim}'
        output_dataset.create_variable(output_variable, shape=value.shape, dtype=value.dtype)
        
        # Copy the value to the new variable
        output_dataset[output_variable][:] = value

# Save the output dataset to a new Zarr file
output_dataset.to_zarr('noaa_air_cube.zarr')