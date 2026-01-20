import numpy as np
import pandas as pd

data1 = "api_data_aadhar_biometric/api_data_aadhar_biometric_0_500000.csv"
data2 = "api_data_aadhar_biometric/api_data_aadhar_biometric_500000_1000000.csv"
data3 = "api_data_aadhar_biometric/api_data_aadhar_biometric_1000000_1500000.csv"

df1 = pd.read_csv(data1)
df2 = pd.read_csv(data2)
df3 = pd.read_csv(data3)

combined_df = pd.concat([df1, df2, df3], ignore_index=True)

print(combined_df.shape)
print(combined_df.head())


date_counts = combined_df.groupby('date').size().reset_index(name='count')
print(date_counts)