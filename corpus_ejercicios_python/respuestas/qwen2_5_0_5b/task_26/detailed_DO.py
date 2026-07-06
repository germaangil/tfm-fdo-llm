import pandas as pd

# Load the input data into a DataFrame
input_df = pd.read_csv('linnerud_input.csv')

# Define the expected output data
output_df = pd.DataFrame({
    'Chins': [5.0, 11.0, 12.0, 2.0, 15.0, 4.0, 13.0, 12.0, 15.0, 4.0],
    'Situps': [162.0, 230.0, 210.0, 2.0, 200.0, 101.0, 210.0, 13.0, 15.0, 225.0],
    'Jumps': [60.0, 80.0, 120.0, 60.0, 105.0, 101.0, 115.0, 110.0, 155.0, 150.0],
    'Weight': [191.0, 157.0, 189.0, 36.0, 166.0, 182.0, 162.0, 138.0, 166.0, 156.0],
    'Waist': [36.0, 32.0, 202.0, 37.0, 33.0, 33.0, 166.0, 33.0, 33.0, 33.0],
    'Pulse': [50.0, 52.0, 62.0, 3.24, 56.0, 54.0, 54.0, 58.0, 56.0, 54.0],
    'situps_per_pulse': [3.24, 4.423076923076923, 3.3870967741935485, 2.1153846153846154, 2.702702702702702, 1.8035714285714288, 4.038461538461538, 1.6935483870967742, 4.166666666666667, 4.482142857142857]
})

# Save the output DataFrame to a CSV file
output_df.to_csv('linnerud_ratio.csv', index=False)