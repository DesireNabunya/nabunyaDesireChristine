import pandas as pd 
import numpy as np

df=pd.read_csv('Housing.csv')
df=df.select_dtypes(include=[np.number]) #printing only the numeric columns
print(df.head())