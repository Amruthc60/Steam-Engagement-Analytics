
import duckdb
from pathlib import Path

base_path = Path(__file__).resolve().parent.parent
con = duckdb.connect(str(base_path / "steam_analytics.duckdb"))

con.execute("SET TimeZone = 'UTC'")

# 1. Core engagement KPIs
print("\n1. CORE ENGAGEMENT KPIs")

print(con.execute("""
    SELECT
        COUNT(DISTINCT pid) AS total_players,
        COUNT(DISTINCT steam_id) AS total_games,
        COUNT(*) AS gameplay_records,
        ROUND(SUM(hours_played), 2) AS total_hours,
        ROUND(AVG(minutes), 2) AS avg_duration_minutes,
        ROUND(
            SUM(hours_played) / COUNT(DISTINCT pid), 2
        ) AS hours_per_player
    FROM steam_playtime
""").df().to_string(index=False))


# 2. Monthly active players
print("\n2. MONTHLY ACTIVE PLAYERS")

print(con.execute("""
    SELECT
        year_month,
        COUNT(DISTINCT pid) AS active_players,
        ROUND(SUM(hours_played), 2) AS total_hours
    FROM steam_playtime
    GROUP BY year_month
    ORDER BY year_month
""").df().to_string(index=False))


# 3. Top 10 games by engagement
print("\n3. TOP 10 GAMES BY PLAYTIME")

print(con.execute("""
    SELECT
        steam_id,
        COUNT(DISTINCT pid) AS unique_players,
        ROUND(SUM(hours_played), 2) AS total_hours
    FROM steam_playtime
    GROUP BY steam_id
    ORDER BY total_hours DESC
    LIMIT 10
""").df().to_string(index=False))


# 4. Peak gameplay start hours
print("\n4. PEAK START HOURS (UTC)")

print(con.execute("""
    SELECT
        start_hour_utc,
        COUNT(*) AS gameplay_records,
        ROUND(SUM(hours_played), 2) AS total_hours
    FROM steam_playtime
    GROUP BY start_hour_utc
    ORDER BY gameplay_records DESC
""").df().to_string(index=False))


# 5. Weekday vs weekend engagement
print("\n5. WEEKDAY VS WEEKEND")

print(con.execute("""
    SELECT
        CASE
            WHEN is_weekend THEN 'Weekend'
            ELSE 'Weekday'
        END AS day_type,
        COUNT(DISTINCT play_date) AS observed_days,
        COUNT(*) AS gameplay_records,
        ROUND(SUM(hours_played), 2) AS total_hours,
        ROUND(
            SUM(hours_played) /
            COUNT(DISTINCT play_date), 2
        ) AS hours_per_day
    FROM steam_playtime
    GROUP BY day_type
""").df().to_string(index=False))

con.close()

