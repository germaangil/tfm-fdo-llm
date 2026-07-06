import xarray as xr
import rasterio
from rasterio.warp import calculate_default_transform, calculate_resampling_options
from rasterio.mercator import from_bounds

# Read the .nc file
ds = xr.open_dataset('noaa_raster.nc')

# Extract the data and create a new coordinate reference system (CRS)
data = ds['air'].values
crs = 'EPSG:4326'  # Change this to the appropriate CRS for your data

# Define the bounds of the data
bounds = (ds['lon'].min().item(), ds['lon'].max().item(), ds['lat'].min().item(), ds['lat'].max().item())

# Calculate the transform and width/height for the GeoTIFF
transform, width, height = calculate_default_transform(crs=crs, source_width=ds.lon.size, source_height=ds.lat.size,
                                                      destination_width=ds.lon.size, destination_height=ds.lat.size,
                                                      origin=(ds['lon'].min().item(), ds['lat'].min().item()))

# Create a rasterio dataset
dataset = rasterio.Dataset(
    driver='GTiff',
    data_type='float32',
    width=ds.lon.size,
    height=ds.lat.size,
    count=1,
    crs=crs,
    transform=transform,
    spatial_ref=from_bounds(*bounds, ds.lon.min().item(), ds.lat.min().item(), ds.lon.max().item(), ds.lat.max().item()),
)

# Write the data to the GeoTIFF file
with rasterio.file(open('noaa_raster_output.tif', 'w'), **dataset) as src:
    src.write(data, 1)