import pandas as pd

def process_input_files(input_files):
    """
    Reads input files from the current working directory and writes the output to a new file.

    Args:
    - input_files (list): A list of input file paths.

    Returns:
    - None
    """
    # Create a dictionary mapping input file names to their respective paths
    input_dict = {os.path.basename(f): f for f in input_files}
    
    # Open the output file
    with open('output.geojson', 'w') as outfile:
        # Iterate over the input files and write them to the output file
        for filename, path in input_dict.items():
            df = pd.read_file(path)
            df.to_json(outfile, orient='records')

if __name__ == "__main__":
    # List of input file paths
    input_files = ['world_countries.shp', 'world_countries.shx', 'world_countries.dbf',
                   'world_countries.prj', 'world_countries.cpg']
    
    # Process the input files
    process_input_files(input_files)