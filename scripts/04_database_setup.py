
import duckdb
from pathlib import Path

base_path = Path(__file__).resolve().parent.parent

csv_path = base_path / "data" / "processed" / "steam_processed.csv"
db_path = base_path / "steam_analytics.duckdb"

# Connect to database
con = duckdb.connect(str(db_path))

# Create SQL table
con.execute("""
    CREATE OR REPLACE TABLE steam_playtime AS
    SELECT *
    FROM read_csv_auto(?)
""", [str(csv_path)])

# Verify imported records
print("\nTOTAL RECORDS:")
print(con.execute("""
    SELECT COUNT(*) AS total_records
    FROM steam_playtime
""").df())

# Inspect database schema
print("\nTABLE STRUCTURE:")
print(con.execute("""
    DESCRIBE steam_playtime
""").df())

# Preview data
print("\nFIRST 5 RECORDS:")
print(con.execute("""
    SELECT *
    FROM steam_playtime
    LIMIT 5
""").df())

con.close()

print("\nDatabase created successfully!")

