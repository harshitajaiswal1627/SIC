# ============================================================
# GLOBAL CORONA PANDEMIC ANALYSIS MINI PROJECT
# ============================================================

# STEP 1 - IMPORT LIBRARIES

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import folium
import os

plt.style.use("ggplot")
from folium.plugins import HeatMap

# ============================================================
# STEP 2 - LOAD DATASET
# ============================================================

print("\nLoading COVID Vaccination Dataset...\n")

current_folder = os.path.dirname(os.path.abspath(__file__))

csv_path = os.path.join(
    current_folder,
    "data",
    "covid",
    "covid-vaccination-doses-per-capita.csv"
)

df = pd.read_csv(csv_path)

print("Dataset Loaded Successfully\n")

# ============================================================
# STEP 3 - DATA INSPECTION
# ============================================================

print("DATA INFORMATION\n")

print(df.info())

print("\nFIRST FIVE ROWS\n")

print(df.head())

print("\nTOTAL RECORDS")

print(len(df))

print("\nTOTAL COUNTRIES")

print(df["Entity"].nunique())

# ============================================================
# STEP 4 - DATA CLEANING
# ============================================================

print("\nConverting Day Column to Datetime...")

df["Day"] = pd.to_datetime(df["Day"])

print("Done")

# ============================================================
# STEP 5 - SET DATE AS INDEX
# ============================================================

print("\nSetting Day as Index...")

df.set_index("Day", inplace=True)

print("Done")

# ============================================================
# STEP 6 - GROUP BY COUNTRY
# ============================================================

print("\nCreating Country Groups...")

country_group = df.groupby("Entity")

print("Done")

# ============================================================
# STEP 7 - SAMPLE COUNTRY OUTPUT
# ============================================================

print("\nSAMPLE COUNTRY DATA\n")

for country, data in country_group:

    print("Country:", country)

    print("Rows:", len(data))

    print(data.head())

    break

# ============================================================
# STEP 8 - CREATE COUNTRY SUMMARY
# ============================================================

print("\nCreating Country Summary DataFrame...")

summary = []

for country, data in country_group:

    latest_record = data.iloc[-1]

    vaccination_value = latest_record[
        "Cumulative COVID-19 vaccinations per 100 people"
    ]

    summary.append(
        [
            country,
            vaccination_value
        ]
    )

summary_df = pd.DataFrame(
    summary,
    columns=[
        "Country",
        "Vaccinations_Per_100"
    ]
)

print("Done")

# ============================================================
# STEP 9 - SORT DATA
# ============================================================

summary_df.sort_values(
    by="Vaccinations_Per_100",
    ascending=False,
    inplace=True
)

summary_df.reset_index(
    drop=True,
    inplace=True
)

# ============================================================
# STEP 10 - TOP 10 COUNTRIES
# ============================================================

print("\nTOP 10 VACCINATED COUNTRIES\n")

print(summary_df.head(10))

# ============================================================
# STEP 11 - BOTTOM 10 COUNTRIES
# ============================================================

print("\nBOTTOM 10 VACCINATED COUNTRIES\n")

print(summary_df.tail(10))

# ============================================================
# STEP 12 - TOP 10 BAR CHART
# ============================================================

print("\nGenerating Top 10 Countries Chart...")

top10 = summary_df.head(10)

plt.figure(figsize=(12, 6))

plt.bar(
    top10["Country"],
    top10["Vaccinations_Per_100"]
)

plt.title(
    "Top 10 Vaccinated Countries"
)

plt.xlabel("Country")

plt.ylabel(
    "Vaccinations Per 100 People"
)

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()

# ============================================================
# STEP 13 - BOTTOM 10 BAR CHART
# ============================================================

print("Generating Bottom 10 Countries Chart...")

bottom10 = summary_df.tail(10)

plt.figure(figsize=(12, 6))

plt.bar(
    bottom10["Country"],
    bottom10["Vaccinations_Per_100"]
)

plt.title(
    "Bottom 10 Vaccinated Countries"
)

plt.xlabel("Country")

plt.ylabel(
    "Vaccinations Per 100 People"
)

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()

# ============================================================
# STEP 14 - HISTOGRAM
# ============================================================

print("Generating Distribution Histogram...")

plt.figure(figsize=(10, 6))

plt.hist(
    summary_df["Vaccinations_Per_100"],
    bins=30
)

plt.title(
    "Distribution of Vaccinations Per 100 People"
)

plt.xlabel(
    "Vaccinations Per 100"
)

plt.ylabel(
    "Frequency"
)

plt.show()

# ============================================================
# STEP 15 - SUMMARY STATISTICS
# ============================================================

print("\nSUMMARY STATISTICS\n")

print(
    summary_df[
        "Vaccinations_Per_100"
    ].describe()
)

# ============================================================
# STEP 16 - BASIC COVID WORLD MAP
# ============================================================

print("\nCreating Basic COVID World Map...")

covid_world_map = folium.Map(
    location=[20, 0],
    zoom_start=2,
    tiles="OpenStreetMap"
)

folium.Marker(
    location=[20, 78],
    popup="COVID Pandemic Analysis"
).add_to(covid_world_map)

basic_map_file = os.path.join(
    current_folder,
    "covid_world_map.html"
)

covid_world_map.save(basic_map_file)

print("Saved : covid_world_map.html")

# ============================================================
# STEP 17 - WORLD VACCINATION MAP
# ============================================================

print("\nCreating Global Vaccination Map...")

geojson_path = os.path.join(
    current_folder,
    "World_Countries_Generalized.geojson"
)

world_map = folium.Map(
    location=[20, 0],
    zoom_start=2,
    tiles="OpenStreetMap"
)

folium.Choropleth(
    geo_data=geojson_path,
    name="choropleth",
    data=summary_df,
    columns=[
        "Country",
        "Vaccinations_Per_100"
    ],
    key_on="feature.properties.name",
    fill_color="YlGnBu",
    fill_opacity=0.8,
    line_opacity=0.3,
    legend_name="COVID Vaccinations Per 100 People"
).add_to(world_map)

folium.LayerControl().add_to(world_map)

vaccination_map_file = os.path.join(
    current_folder,
    "covid_vaccination_world_map.html"
)

world_map.save(vaccination_map_file)

print("Saved : covid_vaccination_world_map.html")

# ============================================================
# STEP 18 - COLORED CHOROPLETH MAP
# ============================================================

print("\nCreating Colored Choropleth Map...")

choropleth_map = folium.Map(
    location=[20, 0],
    zoom_start=2,
    tiles="OpenStreetMap"
)

folium.Choropleth(
    geo_data=geojson_path,
    data=summary_df,
    columns=[
        "Country",
        "Vaccinations_Per_100"
    ],
    key_on="feature.properties.name",
    fill_color="RdYlGn",
    fill_opacity=0.8,
    line_opacity=0.5,
    nan_fill_color="lightgray",
    legend_name="COVID Vaccinations Per 100 People"
).add_to(choropleth_map)

folium.LayerControl().add_to(choropleth_map)

choropleth_file = os.path.join(
    current_folder,
    "covid_choropleth_map.html"
)

choropleth_map.save(choropleth_file)

print("Saved : covid_choropleth_map.html")

# ============================================================
# STEP 19 - VACCINATION CIRCLE MAP
# ============================================================

print("\nCreating Vaccination Circle Map...")

circle_map = folium.Map(
    location=[20, 0],
    zoom_start=2,
    tiles="OpenStreetMap"
)

circle_data = [
    ("Cuba", 21.52, -77.78, 415.88),
    ("Japan", 36.20, 138.25, 346.69),
    ("Chile", -35.67, -71.54, 341.97),
    ("Taiwan", 23.70, 121.00, 291.03),
    ("Cambodia", 12.56, 104.99, 278.03)
]

for country, lat, lon, rate in circle_data:

    folium.Circle(
        location=[lat, lon],
        radius=rate * 1000,
        popup=f"{country}: {rate:.2f}",
        color="blue",
        fill=True,
        fill_color="blue",
        fill_opacity=0.4
    ).add_to(circle_map)

    folium.Marker(
        location=[lat, lon],
        popup=country
    ).add_to(circle_map)

circle_map_file = os.path.join(
    current_folder,
    "vaccination_circle_map.html"
)

circle_map.save(circle_map_file)

print("Saved : vaccination_circle_map.html")

# ============================================================
# STEP 20 - PROJECT CONCLUSIONS
# ============================================================

print("\nPROJECT CONCLUSIONS\n")

print("1. Vaccination coverage varies significantly across countries.")
print("2. Some countries achieved very high vaccination rates.")
print("3. Several countries still have relatively low vaccination coverage.")
print("4. The dataset demonstrates global differences in vaccine rollout.")
print("5. Data visualization helps understand worldwide vaccination trends.")

print("\nPROJECT COMPLETED SUCCESSFULLY")