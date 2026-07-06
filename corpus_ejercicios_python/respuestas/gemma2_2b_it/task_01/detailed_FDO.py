import xarray as xr
import rasterio
from rasterio.transform import Affine
from netCDF4 import Dataset
import geopandas as gpd
import os

# Read the input NetCDF file
noaa_raster = xr.open_dataset('noaa_raster.nc')

# Extract the 'air' data
air = noaa_raster.air

# Create a GeoTIFF writer
with rasterio.open('noaa_raster_output.tif', 'w',
                   driver='GTiff',
                   height=air.shape[0],
                   width=air.shape[1],
                   count=1,
                   crs='EPSG:4326',
                   transform=Affine(
                       (air.shape[1] / 1000, air.shape[0] / 1000, 0, 0, 0, 0)
                   ),
                   dtype=air.dtype) as dst:
    dst.write(air.values)