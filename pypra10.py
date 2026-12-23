import seaborn as sns
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl

df = sns.load_dataset("iris")

sepal = np.array(df['sepal_length'])

print(sepal[:5])
print(sepal.shape)

filtered_df = df[df['petal_length'] > 4.5]

print(filtered_df)

print(filtered_df['species'].value_counts())