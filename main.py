import csv
import requests

URL = "https://api.carbonintensity.org.uk/intensity/date"

# 1. Ask the API for today's data
response = requests.get(URL, timeout=10)
response.raise_for_status()  # stop if something went wrong
records = response.json()["data"]

# 2. Save it to a CSV file
with open("carbon_intensity.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["from", "to", "forecast", "actual", "index"])
    for record in records:
        intensity = record["intensity"]
        writer.writerow([
            record["from"],
            record["to"],
            intensity["forecast"],
            intensity["actual"],
            intensity["index"],
        ])

print(f"Saved {len(records)} rows")