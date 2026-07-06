import xarray as xr
from dask.diagnostics import ProgressBar
from netCDF4 import Dataset
from rasterio.merge import merge as merge_raster
from rasterio.features import shapes
from rasterio.warp import calculate_default_transform, reproject, Resampling
from rasterio.io import MemoryFile
from osgeo import gdal

# Read the input file
ds = xr.open_dataset('noaa_raster.nc')

# Sum the 'air' variable
output_data = ds['air'].sum(dim=('lat', 'lon'))

# Extract coordinates and create a new Dataset
coords = ds.coords
new_ds = xr.Dataset(data_vars=dict(output=output_data), coords=coords)

# Write the output to a temporary NetCDF file
tmp_nc = MemoryFile('tmp.nc', 'w', format='NETCDF4')
new_ds.to_netcdf(tmp_nc)

# Read the temporary NetCDF file as a raster using GDAL
with Dataset('tmp.nc', mode='r') as src:
    band = gdal.Band(src.getRasterBand(1))

# Create a new empty GeoTIFF file
with MemoryFile() as mem_file:
    with mem_file.new_raster_dataset(
            driver='GTiff',
            height=len(output_data),
            width=len(output_data[0]),
            count=1,
            dtype=band.DataType,
            crs=ds.crs,
            transform=calculate_default_transform(ds.crs, ds.sizes, *ds.coords['lon'].values, *ds.coords['lat'].values),
    ) as dst:
        for i, (y, x) in enumerate(shapes(ds.sizes, ds.crs)):
            dst.write(band.Read(i + 1), 1, shapes(ds.sizes, ds.crs)[i], out_shape=ds.sizes)

# Save the GeoTIFF to the output file
with open('noaa_raster_output.tif', 'wb') as f:
    f.write(mem_file.read())