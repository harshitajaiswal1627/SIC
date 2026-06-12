# Weather Data Exploration Assignment
# ----------------------------------
# Generates a mock dataset, processes it, computes statistics, and visualizes patterns.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Part A: Data Processing
# -----------------------------

# Generate dates for 2025
dates = pd.date_range(start="2025-01-01", end="2025-12-31")

# Random weather data
np.random.seed(42)  # reproducibility
temperature = np.random.randint(10, 40, size=len(dates))   # 10°C to 40°C
humidity = np.random.randint(40, 90, size=len(dates))      # 40% to 90%
rainfall = np.random.choice([0, 2, 5, 10, 20, 50], size=len(dates),
                            p=[0.5,0.2,0.1,0.1,0.05,0.05])
windspeed = np.random.randint(5, 25, size=len(dates))      # 5 to 25 km/h

# Assign weather condition based on rainfall
conditions = []
for r in rainfall:
    if r == 0:
        conditions.append("Sunny")
    elif r <= 10:
        conditions.append("Rainy")
    elif r <= 20:
        conditions.append("Cloudy")
    else:
        conditions.append("Stormy")

# Create DataFrame
df = pd.DataFrame({
    "Date": dates,
    "Temperature": temperature,
    "Humidity": humidity,
    "Rainfall": rainfall,
    "WindSpeed": windspeed,
    "WeatherCondition": conditions
})

# Check for missing values
print("Missing values:\n", df.isnull().sum())

# Replace missing values (simulate)
df['Temperature']=df['Temperature'].fillna(df['Temperature'].mean())
df['Rainfall']=df['Rainfall'].fillna(0)

# Extract Month, Quarter, Season
df['Month'] = df['Date'].dt.month
df['Quarter'] = df['Date'].dt.quarter

def get_season(month):
    if month in [12,1,2]:
        return 'Winter'
    elif month in [3,4,5]:
        return 'Spring'
    elif month in [6,7,8]:
        return 'Summer'
    else:
        return 'Autumn'

df['Season'] = df['Month'].apply(get_season)

# Temperature Categories
def temp_category(temp):
    if temp < 15:
        return 'Cold'
    elif 15 <= temp <= 30:
        return 'Moderate'
    else:
        return 'Hot'

df['TempCategory'] = df['Temperature'].apply(temp_category)

# -----------------------------
# Part B: Descriptive Statistics
# -----------------------------

# Central Tendency
mean_temp = df['Temperature'].mean()
median_temp = df['Temperature'].median()
mode_temp = df['Temperature'].mode()[0]

# Dispersion
variance_temp = df['Temperature'].var()
std_temp = df['Temperature'].std()
range_temp = df['Temperature'].max() - df['Temperature'].min()

# Rainfall Analysis
total_rainfall = df['Rainfall'].sum()
avg_monthly_rainfall = df.groupby('Month')['Rainfall'].mean()
max_daily_rainfall = df['Rainfall'].max()

# Humidity Analysis
avg_humidity = df['Humidity'].mean()
min_humidity = df['Humidity'].min()
max_humidity = df['Humidity'].max()

print("\n--- Descriptive Statistics ---")
print(f"Mean Temperature: {mean_temp:.2f} °C")
print(f"Median Temperature: {median_temp:.2f} °C")
print(f"Mode Temperature: {mode_temp:.2f} °C")
print(f"Variance of Temperature: {variance_temp:.2f}")
print(f"Standard Deviation of Temperature: {std_temp:.2f}")
print(f"Range of Temperature: {range_temp:.2f}")
print(f"Total Annual Rainfall: {total_rainfall} mm")
print("Average Monthly Rainfall:\n", avg_monthly_rainfall)
print(f"Maximum Daily Rainfall: {max_daily_rainfall} mm")
print(f"Average Humidity: {avg_humidity:.2f}%")
print(f"Minimum Humidity: {min_humidity}%")
print(f"Maximum Humidity: {max_humidity}%")

# -----------------------------
# Part C: Data Visualization
# -----------------------------

# 1. Temperature Trend
plt.figure(figsize=(10,5))
plt.plot(df['Date'], df['Temperature'], color='orange')
plt.title("Temperature Trend")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.show()

# 2. Monthly Rainfall
monthly_rainfall = df.groupby('Month')['Rainfall'].sum()
monthly_rainfall.plot(kind='bar', figsize=(8,5), color='blue')
plt.title("Monthly Rainfall")
plt.xlabel("Month")
plt.ylabel("Total Rainfall (mm)")
plt.show()

# 3. Rainfall Distribution
plt.hist(df['Rainfall'], bins=20, color='skyblue', edgecolor='black')
plt.title("Rainfall Distribution")
plt.xlabel("Rainfall (mm)")
plt.ylabel("Frequency")
plt.show()

# 4. Temperature vs Humidity
plt.scatter(df['Temperature'], df['Humidity'], alpha=0.6, color='green')
plt.title("Temperature vs Humidity")
plt.xlabel("Temperature (°C)")
plt.ylabel("Humidity (%)")
plt.show()

# 5. Weather Condition Distribution
df['WeatherCondition'].value_counts().plot(kind='pie', autopct='%1.1f%%', figsize=(6,6))
plt.title("Weather Condition Distribution")
plt.show()

# -----------------------------
# Expected Outcomes
# -----------------------------

print("\n--- Expected Outcomes ---")
print("Month with highest rainfall:", monthly_rainfall.idxmax())
print("Season with highest average temperature:", df.groupby('Season')['Temperature'].mean().idxmax())
print("Correlation between Temperature & Humidity:", df['Temperature'].corr(df['Humidity']))
print("Number of Rainy Days:", df[df['WeatherCondition'] == 'Rainy'].shape[0])