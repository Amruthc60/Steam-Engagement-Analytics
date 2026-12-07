
import pandas as pd
from pathlib import Path

# Define file paths
base_path = Path(__file__).resolve().parent.parent
file_path = base_path / "data" / "clean" / "steam.csv.gz"

# Load dataset
df = pd.read_csv(file_path)

# Convert timestamps
df["approximate_session_start"] = pd.to_datetime(
    df["approximate_session_start"], utc=True
)

df["approximate_session_end"] = pd.to_datetime(
    df["approximate_session_end"], utc=True
)

# Feature engineering
df["play_date"] = df["approximate_session_start"].dt.date

df["year_month"] = df["approximate_session_start"].dt.strftime("%Y-%m")

df["day_of_week"] = df["approximate_session_start"].dt.day_name()

df["start_hour_utc"] = df["approximate_session_start"].dt.hour

df["is_weekend"] = (
    df["approximate_session_start"].dt.dayofweek >= 5
)

df["hours_played"] = df["minutes"] / 60

# Categorize gameplay duration
df["duration_category"] = pd.cut(
    df["minutes"],
    bins=[0, 15, 30, 60, 120, float("inf")],
    labels=[
        "Very Short",
        "Short",
        "Medium",
        "Long",
        "Very Long"
    ]
)

# Display engineered features
print("\nNEW FEATURES:")

print(df[[
    "play_date",
    "year_month",
    "day_of_week",
    "start_hour_utc",
    "is_weekend",
    "hours_played",
    "duration_category"
]].head())

print("\nDURATION DISTRIBUTION:")
print(df["duration_category"].value_counts())

print("\nTOTAL HOURS PLAYED:")
print(round(df["hours_played"].sum(), 2))

# Create output folder
output_path = base_path / "data" / "processed"
output_path.mkdir(parents=True, exist_ok=True)

# Export processed dataset
df.to_csv(
    output_path / "steam_processed.csv",
    index=False
)

print("\nProcessed dataset saved successfully!")
print("Final dataset shape:", df.shape)

