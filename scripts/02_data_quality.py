
import pandas as pd
from pathlib import Path

file_path = Path(__file__).resolve().parent.parent / "data" / "clean" / "steam.csv.gz"

df = pd.read_csv(file_path)

# Convert timestamps to datetime
df["approximate_session_start"] = pd.to_datetime(
    df["approximate_session_start"], utc=True, errors="coerce"
)

df["approximate_session_end"] = pd.to_datetime(
    df["approximate_session_end"], utc=True, errors="coerce"
)

# Check unique participants and games
print("\nUNIQUE PARTICIPANTS:")
print(df["pid"].nunique())

print("\nUNIQUE GAMES:")
print(df["steam_id"].nunique())

# Check duplicate records
print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

# Check invalid timestamps
print("\nINVALID TIMESTAMPS:")
print(df[["approximate_session_start",
          "approximate_session_end"]].isna().sum())

# Check invalid gameplay durations
print("\nNEGATIVE DURATIONS:")
print((df["minutes"] < 0).sum())

print("\nZERO DURATIONS:")
print((df["minutes"] == 0).sum())

# Check session chronology
print("\nEND BEFORE START:")
print((df["approximate_session_end"] <
       df["approximate_session_start"]).sum())

# Duration statistics
print("\nDURATION STATISTICS:")
print(df["minutes"].describe(
    percentiles=[0.25, 0.5, 0.75, 0.95, 0.99]
))

# Dataset date range
print("\nDATE RANGE:")
print("Start:", df["approximate_session_start"].min())
print("End:", df["approximate_session_end"].max())

