import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("city_day.csv")

print("\n===================================")
print("     AIR QUALITY DATA ANALYSIS")
print("===================================")

# DATA CLEANING

print("\nOriginal Dataset Shape:", df.shape)

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

df = df.drop_duplicates()

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

df = df.dropna(subset=["City", "Date", "AQI"])

pollutants = [
    "PM2.5", "PM10", "NO", "NO2", "NOx",
    "NH3", "CO", "SO2", "O3", "Benzene",
    "Toluene", "Xylene"
]

for column in pollutants:
    df[column] = df[column].fillna(df[column].median())

df.to_csv("cleaned_air_quality.csv", index=False)

print("\nCleaned Dataset Shape:", df.shape)
print("\nCleaned dataset saved successfully!")

# NUMPY STATISTICAL ANALYSIS

aqi = df["AQI"].to_numpy()

print("\n===================================")
print("       NUMPY STATISTICS")
print("===================================")

print("\nAverage AQI:", round(np.mean(aqi), 2))

print("Maximum AQI:", np.max(aqi))

print("Minimum AQI:", np.min(aqi))

print("Median AQI:", round(np.median(aqi), 2))

print("Standard Deviation:", round(np.std(aqi), 2))

# AIR QUALITY CATEGORY

print("\n===================================")
print("       AIR QUALITY CATEGORY")
print("===================================")

average_aqi = np.mean(aqi)

if average_aqi <= 50:
    category = "Good"
elif average_aqi <= 100:
    category = "Satisfactory"
elif average_aqi <= 200:
    category = "Moderate"
elif average_aqi <= 300:
    category = "Poor"
elif average_aqi <= 400:
    category = "Very Poor"
else:
    category = "Severe"

print("Average AQI Category:", category)
print("\nAnalysis completed successfully!")