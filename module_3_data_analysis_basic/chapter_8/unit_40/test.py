import json
import os

current_folder = os.path.dirname(os.path.abspath(__file__))

geojson_path = os.path.join(
    current_folder,
    "World_Countries_Generalized.geojson"
)

with open(geojson_path, encoding="utf-8") as f:
    data = json.load(f)

print(data["features"][0]["properties"])