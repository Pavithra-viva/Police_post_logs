import pandas as pd

# Load dataset
df = pd.read_csv("traffic_stops - traffic_stops_with_vehicle_number.csv")

# View first 5 rows
print(df.head())

# Remove fully empty columns
df = df.dropna(axis=1, how="all")

# Fill missing values
df = df.fillna({
    "driver_gender": "Unknown",
    "driver_race": "Unknown",
    "search_type": "None",
})

# Save cleaned file
df.to_csv("cleaned_traffic_stops.csv", index=False)

print("Cleaning Done! File saved as cleaned_traffic_stops.csv")
