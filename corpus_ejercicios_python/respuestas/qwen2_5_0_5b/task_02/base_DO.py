import os

def transform_input_to_geojson(input_files):
    """
    Transforms a list of input files to a GeoJSON file.
    
    :param input_files: List of filenames of the input files.
    :return: Path to the transformed GeoJSON file.
    """
    geojson_file = f"world_countries.geojson"
    with open(geojson_file, 'w') as outfile:
        for filename in input_files:
            with open(filename, 'r') as infile:
                data = infile.read()
                outfile.write(f"{data}\n")
    return geojson_file

# Example usage
input_files = ['world_countries.shp', 'world_countries.shx', 'world_countries.dbf', 'world_countries.prj', 'world_countries.cpg']
transformed_geojson = transform_input_to_geojson(input_files)
print(transformed_geojson)