import xarray as xr
import zarr

def convert_nc_to_zarr(input_file, output_file):
  """Converts a NetCDF file to a Zarr file.

  Args:
    input_file: Path to the input NetCDF file.
    output_file: Path to the output Zarr file.
  """

  # Load the NetCDF file
  ds = xr.open_dataset(input_file)

  # Create a Zarr dataset
  zarr_ds = zarr.open(output_file, mode='w')

  # Write the data to the Zarr dataset
  zarr_ds.append(ds.to_zarr())

  # Close the Zarr dataset
  zarr_ds.close()

# Call the function to convert the input file to the output file
convert_nc_to_zarr('noaa_air_grid.nc', 'noaa_air_cube.zarr')