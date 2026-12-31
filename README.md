# Carbon Intensity Tracker

A small Python project that gets today's electricity carbon intensity data for Great Britain from an API and saves it to a CSV file.

## What is carbon intensity?

It is the amount of carbon dioxide released for each unit of electricity, measured in grams of CO2 per kilowatt-hour (gCO2/kWh). Lower numbers mean cleaner electricity.

## What it does

1. Calls the [Carbon Intensity API](https://carbonintensity.org.uk/) (no API key needed)
2. Reads the JSON response
3. Saves one row for each half hour to `carbon_intensity.csv`

## The data

| Column     | Meaning                                  |
|------------|------------------------------------------|
| `from`     | Start of the half hour (UTC)             |
| `to`       | End of the half hour (UTC)               |
| `forecast` | Predicted carbon intensity (gCO2/kWh)    |
| `actual`   | Estimated actual value (may be blank)    |
| `index`    | Rating from "very low" to "very high"    |

## How to run it

You need Python 3 installed. These commands are for Mac or Linux. Run them in a terminal, from the project folder.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests
python main.py
```

Each run replaces the previous CSV file.

## What I practised

- Calling an API with `requests`
- Working with lists and dictionaries
- Writing CSV files
- Using a virtual environment
- Publishing a project to GitHub

## Data source

Data from the [Carbon Intensity API](https://carbonintensity.org.uk/), provided by the National Energy System Operator (NESO) under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) licence.