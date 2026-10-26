import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("cleaned_air_quality.csv")
df["Date"] = pd.to_datetime(df["Date"])
os.makedirs("graphs", exist_ok=True)

# 1. Bar chart - top 5 cities by average AQI
c = df.groupby("City")["AQI"].mean().sort_values(ascending=False).head(5)
c.plot(kind="bar", color="tomato")
plt.title("Top 5 Cities by Average AQI")
plt.xlabel("City"); plt.ylabel("Average AQI")
plt.xticks(rotation=45); plt.tight_layout()
plt.savefig("graphs/bar_chart.png"); plt.show()

# 2. Line chart - average AQI by year
y = df.groupby(df["Date"].dt.year)["AQI"].mean()
y.plot(kind="line", marker="o")
plt.title("Average AQI by Year")
plt.xlabel("Year"); plt.ylabel("Average AQI")
plt.grid(True); plt.tight_layout()
plt.savefig("graphs/line_chart.png"); plt.show()

# 3. Histogram - AQI distribution
plt.hist(df["AQI"], bins=30, edgecolor="black")
plt.title("Air Quality Distribution")
plt.xlabel("AQI"); plt.ylabel("Frequency")
plt.savefig("graphs/histogram.png"); plt.show()

# 4. Scatter plot - PM2.5 vs AQI
plt.scatter(df["PM2.5"], df["AQI"], alpha=0.3, s=10)
plt.title("PM2.5 vs AQI")
plt.xlabel("PM2.5"); plt.ylabel("AQI")
plt.savefig("graphs/scatter_plot.png"); plt.show()

# 5. Heatmap - correlation
cols = ["PM2.5","PM10","NO","NO2","NOx","NH3",
        "CO","SO2","O3","Benzene","Toluene","Xylene","AQI"]
plt.figure(figsize=(10, 8))
sns.heatmap(df[cols].corr(), annot=True, fmt=".2f", cmap="coolwarm")
plt.title("Correlation Between Pollutants")
plt.tight_layout()
plt.savefig("graphs/heatmap.png"); plt.show()