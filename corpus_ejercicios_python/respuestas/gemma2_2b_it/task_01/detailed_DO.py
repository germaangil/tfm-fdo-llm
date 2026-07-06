import xarray as xr
import rasterio
from rasterio.transform import Affine
from netCDF4 import Dataset
import numpy as np

# Load input data
noaa_raster = xr.open_dataset('noaa_raster.nc')

# Create output raster
with rasterio.open('noaa_raster_output.tif', 'w', 
                   driver='GTiff', 
                   height=noaa_raster.shape[0], 
                   width=noaa_raster.shape[1], 
                   count=1, 
                   dtype=noaa_raster.attrs['dtype'], 
                   crs=noaa_raster.attrs['spatial_ref'], 
                   transform=noaa_raster.attrs['spatial_ref'],
                   nodata=noaa_raster.attrs['nodata']) as dst:
    dst.write(noaa_raster.data, 
              1)