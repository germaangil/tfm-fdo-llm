import xarray as xr
from rasterio.warp import calculate_default_transform, calculate_default_width, calculate_default_height
from rasterio.mercator import Mercator
from rasterio.features import shapes
import geopandas as gpd
from shapely.geometry import box
import numpy as np
from osgeo import gdal

# Read input NetCDF file
ds = xr.open_dataset('noaa_raster.nc')

# Extract 'air' variable and reproject to EPSG:4326 (WGS84)
air = ds['air'].to_array()
air = air.reproject(Mercator(lat_0=50.0, x_0=300.0))

# Calculate GeoTIFF bounds
bounds = box(*[ds.coords['lon'].values[0], ds.coords['lat'].values[0], ds.coords['lon'].values[-1], ds.coords['lat'].values[-1]])

# Create GeoDataFrame for GeoTIFF metadata
gdf = gpd.GeoDataFrame(geometry=shapes(air, transform=True), crs='EPSG:4326')

# Write GeoTIFF output file
with gdal.AutoCropBest(gdf.crs, bounds) as crop_box:
    with gdal.AutoIface(4, 1) as driver:
        with gdal.File(output='noaa_raster_output.tif', driver=driver) as out_dataset:
            out_dataset.SetProjection(gdf.crs)
            out_dataset.SetGeoTransform(calculate_default_transform(*crop_box))
            out_dataset.SetExtent(*crop_box)
            out_dataset.GetRasterBand(1).WriteArray(air)
            out_dataset.FlushCache()