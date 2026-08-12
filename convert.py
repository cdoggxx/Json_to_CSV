import csv
import json

with open("data.json", "r") as f:
    data = json.load(f)

# Extract records under 'bathymetry'
bathymetry_dict = data.get("bathymetry", {})
records = list(bathymetry_dict.values())

if records:
    # Use keys from the first record as CSV column headers
    headers = list(records[0].keys())

    with open("data.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(records)

    print("CSV file saved as 'data.csv'.")
else:
    print("No bathymetry records found.")