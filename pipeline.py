import pandas as pd
import time
from pathlib import Path


def extract(input_path):
    """Read the penguin dataset."""
    return pd.read_csv(input_path)


def transform(data):
    """Clean, convert, and summarize penguin data."""
    data = data.copy()

    # Remove rows with missing measurements
    data = data.dropna(subset=[
        "species",
        "island",
        "bill_length_mm",
        "bill_depth_mm",
        "flipper_length_mm",
        "body_mass_g"
    ])

    # Remove invalid body mass values
    data = data[data["body_mass_g"] > 0].copy()

    # Convert grams to kilograms
    data["body_mass_kg"] = data["body_mass_g"] / 1000

    # Calculate average body mass by species and island
    summary = data.groupby(["species", "island"]).agg(
        average_mass_kg=("body_mass_kg", "mean"),
        penguin_count=("body_mass_kg", "count")
    ).reset_index()

    summary["average_mass_kg"] = summary["average_mass_kg"].round(3)

    return summary


def load(data, output_path):
    """Save the summarized data to a CSV file."""
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(output_path, index=False)


def main():
    start = time.perf_counter()

    raw_data = extract("data/penguins.csv")
    summary = transform(raw_data)
    load(summary, "output/summary.csv")

    # Report pipeline metrics
    accepted = int(summary["penguin_count"].sum())

    print("Penguin ETL pipeline complete!")
    print(f"Records read: {len(raw_data)}")
    print(f"Records rejected: {len(raw_data) - accepted}")
    print(f"Records written: {len(summary)}")
    print(f"Execution time: {time.perf_counter() - start:.3f} seconds")


if __name__ == "__main__":
    main()