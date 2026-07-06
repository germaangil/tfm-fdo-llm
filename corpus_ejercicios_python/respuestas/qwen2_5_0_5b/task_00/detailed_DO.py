import xarray as xr

# Input data files
input_files = [
    "noaa_air_grid.nc",
    # Add other input files here
]

# Output data file
output_file = "noaa_air_cube.zarr"

# Create a new Xarray Dataset to hold the transformed data
transformed_dataset = xr.Dataset()

# Iterate over all input files and transform them into the expected output format
for filename in input_files:
    with xr.open_dataset(filename) as original_data:
        # Assuming the data has been correctly read and processed
        # For example, if the data is already in the correct format, you can directly use it
        transformed_data = original_data.air
        transformed_dataset[filename[:-4]] = transformed_data

# Save the transformed dataset to the output file
transformed_dataset.to_zarr(output_file)

print(f"Output saved successfully to {output_file}")