import pandas as pd
import numpy as np

df = pd.read_csv("cleaned_air_quality.csv")

aqi = df["AQI"].to_numpy()

print("AIR QUALITY STATISTICS")
print("Average AQI:", round(np.mean(aqi), 2))
print("Maximum AQI:", np.max(aqi))
print("Minimum AQI:", np.min(aqi))
print("Median AQI:", np.median(aqi))
print("Standard Deviation:", round(np.std(aqi), 2))
