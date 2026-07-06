import xarray as xr
import numpy as np
from netCDF4 import Dataset
import os

def read_input_files():
    # Assuming the input files are in the current working directory
    input_files = [f"noaa_raster_{i}.nc" for i in range(1, 10)]  # Example list of input files
    return input_files

def process_data(input_files):
    # Process each input file to extract the 'air' raster grid layer
    outputs = []
    for filename in input_files:
        dataset = xr.open_dataset(filename)
        air = dataset["air"]
        spatial_ref = dataset["spatial_ref"]
        
        # Convert the 'air' array to GeoTIFF format
        geo_tif = f"{filename[:-4]}_output.tif"
        geo_tif_path = os.path.join("output", geo_tif)
        geo_tif_dataset = xr.Dataset({
            "geo_tif": geo_tif,
            "air": (["time", "lon", "lat"], air.values),
            "spatial_ref": (["time", "lon", "lat"], spatial_ref.values)
        })
        
        # Save the GeoTIFF to disk
        geo_tif_dataset.to_netcdf(geo_tif_path)
        outputs.append(geo_tif_path)
    
    return outputs

input_files = read_input_files()
outputs = process_data(input_files)

# Output the results
for output in outputs:
    print(output)