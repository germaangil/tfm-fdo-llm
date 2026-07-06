import xarray as xr

# Read the input data from the first file
input_data = xr.open_dataset('noaa_raster.nc')

# Transform the input data to the expected format for the output file
output_data = input_data.rename({'air': 'data', 'spatial_ref': 'ref'})

# Write the transformed data to the output file
output_data.to_netcdf('noaa_raster_output.tif')