import xarray as xr
from osgeo import gdal
from osgeo.osr import SpatialReference
from shapely.geometry import box
from datetime import datetime
import xml.etree.ElementTree as ET

# Read the input NetCDF file
data = xr.open_dataset('noaa_raster.nc')

# Extract the 'air' variable and convert to numpy array
air = data['air'].values

# Define the GeoTIFF output parameters
crs = SpatialReference()
crs.SetWellKnownGeogCS('WGS84')
bounds = box(*[data.coords['lon'].values, data.coords['lat'].values]).bounds

# Create an empty GeoTIFF dataset
driver = gdal.GetDriverByName('GTiff')
output_file = driver.Create('noaa_raster_output.tif', bounds[2] - bounds[0], bounds[3] - bounds[1], 1, gdal.GDT_Float32)
output_file.SetProjection(crs.ExportToWkt())
output_file.SetGeoTransform((bounds[0], bounds[1]_inverse_meters_per_pixel, 0, bounds[3], 0, bounds[2]_inverse_meters_per_pixel))

# Write the data to the GeoTIFF file
output_file.GetRasterBand(1).WriteArray(air)
output_file = None  # Close the file

# Generate FAIR metadata for the input file
input_fdo = ET.Element('rdf:RDF', {'xmlns:rdf': 'http://www.w3.org/1999/02/22-rdf-syntax-ns', 'xmlns:dcterms': 'http://purl.org/dc/terms/', 'xmlns:xsd': 'http://www.w3.org/2001/XMLSchema#', 'xmlns:vcard': 'http://www.w3.org/2001/vcard-rdf', 'xmlns:geo': 'http://www.opengis.net/ont/geosparql#', 'xmlns:dcat': 'http://www.w3.org/ns/dcat#', 'xmlns:dctypes': 'http://purl.org/dc/dcmitype/', 'xmlns:prov': 'http://www.w3.org/ns/prov#', 'xmlns:ro': 'http://purl.org/spar/ro/1.1', 'xmlns:xsd': 'http://www.w3.org/2001/XMLSchema#', 'xmlns:ro-vocab': 'http://purl.org/spar/ro/vocab#', 'xmlns:ro-xml': 'http://purl.org/spar/ro/xml#', 'xmlns:ro-json': 'http://purl.org/spar/ro/json#', 'xmlns:ro