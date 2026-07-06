import xarray as xr
import os

def transform_data(input_file, output_file):
  """
  Reads input data from a NetCDF file, transforms it to a zarr file,
  and writes the transformed data to a new file.

  Args:
    input_file: Path to the input NetCDF file.
    output_file: Path to the output zarr file.
  """

  # Read the input NetCDF file
  ds = xr.open_dataset(input_file)

  # Create a new zarr dataset
  ds_zarr = ds.to_zarr()

  # Write the zarr dataset to the output file
  ds_zarr.to_zarr(output_file)

# Example usage
input_file = "noaa_air_grid.nc"
output_file = "noaa_air_cube.zarr"
transform_data(input_file, output_file)