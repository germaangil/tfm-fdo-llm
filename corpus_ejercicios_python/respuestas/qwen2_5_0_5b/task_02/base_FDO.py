import os
from fiona import Feature, MemoryLayer
from fiona.crs import from_crs
from fiona.utils import get_file_extension

def load_shapefile(file_path):
    """
    Loads an ESRI Shapefile into a memory layer.
    
    :param file_path: Path to the shapefile.
    :return: A memory layer representing the shapefile.
    """
    with open(file_path, 'r') as file:
        data = file.read()
    return MemoryLayer(data, from_crs(from_crs('EPSG:4326')))

def write_geojson_to_file(input_file, output_file):
    """
    Writes a GeoJSON feature collection to a file.
    
    :param input_file: Path to the input GeoJSON file.
    :param output_file: Path to the output GeoJSON file.
    """
    with open(output_file, 'w') as file:
        file.write(f"{{\"type\": \"FeatureCollection\", \"name\": \"{input_file.stem}\", \"crs\": {from_crs('EPSG:4326')}}}\n")
        file.write(f"{{{input_file.name.split('.')[0]}}}\n")

def main():
    # Input files
    input_files = ['world_countries.shp', 'world_countries.shx', 'world_countries.dbf', 'world_countries.prj', 'world_countries.cpg']
    output_file = 'world_countries.geojson'
    
    # Process each input file
    for i, file_name in enumerate(input_files):
        if not os.path.exists(file_name):
            print(f"Warning: Skipping file '{file_name}' due to missing or invalid path.")
            continue
        
        # Load the input file
        input_layer = load_shapefile(os.path.join(os.getcwd(), file_name))
        
        # Write the GeoJSON feature collection to the output file
        write_geojson_to_file(file_name, output_file)
        
        print(f"Wrote GeoJSON features from {file_name} to {output_file}")

if __name__ == "__main__":
    main()