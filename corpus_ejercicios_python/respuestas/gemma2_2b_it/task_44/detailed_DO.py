import pandas as pd
import numpy as np

def process_data(input_file):
    df = pd.read_csv(input_file)
    class_counts = df['class'].value_counts().to_frame(name='count').reset_index(name='class')
    return class_counts

titanic_class_counts = process_data('titanic_vc_input.csv')
titanic_class_counts.to_csv('titanic_class_counts.csv', index=False)