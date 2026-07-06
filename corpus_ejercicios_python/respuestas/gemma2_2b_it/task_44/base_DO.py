import pandas as pd

def process_data(input_file):
  df = pd.read_csv(input_file)
  class_counts = df['class'].value_counts().to_frame(name='count')
  class_counts = class_counts.reset_index()
  class_counts = class_counts.rename(columns={'index': 'class'})
  class_counts.to_csv('titanic_class_counts.csv', index=False)

# Get the input file names
input_files = [f for f in os.listdir('.') if f.endswith('.csv')]

# Process each input file
for input_file in input_files:
  process_data(input_file)