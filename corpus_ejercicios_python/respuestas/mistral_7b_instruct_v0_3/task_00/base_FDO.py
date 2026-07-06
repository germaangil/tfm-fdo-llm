import xarray as xr
import zarr
import datetime
import os
import shutil
from pathlib import Path
from urllib.parse import urlparse

def generate_fdo(file_path, file_name, encoding_format, content_size):
    return {
        "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
        "identifier (PID)": f"https://doi.org/10.1175/1520-0477(1996)077<0437:TNYRP>{str(hash(file_path))[::-1][:8].upper()}>2.0.CO;2",
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "name": f"Task 0 ({file_name}) - format_conversion",
        "description": f"Convert the input multidimensional {file_name.split('.')[-1]} climate file (NOAA NCEP Reanalysis) into an optimized cloud-native Zarr data store. Preserve all coordinates and variables.",
        "creator": "German (UPM)",
        "keywords": f"FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, climatology, format_conversion",
        "scientific context": f"climatology / format_conversion",
        "domain metadata": {"data_provider": "NOAA", "variable": "air_temperature"},
        "file": {
            "name": file_name,
            "encodingFormat": encoding_format,
            "contentSize": content_size
        },
        "provenance (CreateAction)": {
            "input": file_name,
            "output": file_name.replace(".nc", ".zarr"),
            "instrument": "Python Scientific Data Stack"
        }
    }

def convert_to_zarr(ds, output_file):
    ds.to_zarr(output_file)

def main():
    input_file = "noaa_air_grid.nc"
    output_file = "noaa_air_cube.zarr"

    # Read input file
    ds = xr.open_dataset(input_file)

    # Generate FAIR metadata for input file
    input_fdo = generate_fdo(input_file, input_file.split('.')[0], "application/x-netcdf", os.path.getsize(input_file))

    # Convert to Zarr and generate FAIR metadata for output file
    convert_to_zarr(ds, output_file)
    output_fdo = generate_fdo(output_file, output_file.split('.')[0], "application/vnd.zarr", os.path.getsize(output_file))

    # Write FAIR metadata to files
    with open(input_file + ".json", "w") as f:
        json.dump(input_f