import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("cleaned_air_quality.csv")

# Bar Graph

city_aqi = df.groupby("City")["AQI"].mean().head(5)

city_aqi.plot(kind="bar")
plt.title("Average AQI of 5 Cities")
plt.xlabel("City")
plt.ylabel("Average AQI")
plt.show()

# Histogram

plt.hist(df["AQI"], bins=10)
plt.title("Air Quality Distribution")
plt.xlabel("AQI")
plt.ylabel("Frequency")
plt.show()
