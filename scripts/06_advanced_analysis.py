
import duckdb
from pathlib import Path

base_path = Path(__file__).resolve().parent.parent
con = duckdb.connect(str(base_path / "steam_analytics.duckdb"))

con.execute("SET TimeZone = 'UTC'")

# 1. Month-over-month growth
print("\n1. MONTH-OVER-MONTH GROWTH")

print(con.execute("""
    WITH monthly AS (
        SELECT
            year_month,
            COUNT(DISTINCT pid) AS active_players,
            SUM(hours_played) AS total_hours
        FROM steam_playtime
        WHERE year_month BETWEEN '2024-12' AND '2025-09'
        GROUP BY year_month
    ),
    growth AS (
        SELECT *,
            LAG(active_players) OVER (
                ORDER BY year_month
            ) AS previous_players,
            LAG(total_hours) OVER (
                ORDER BY year_month
            ) AS previous_hours
        FROM monthly
    )
    SELECT
        year_month,
        active_players,
        ROUND(total_hours, 2) AS total_hours,
        ROUND(
            100.0 * (active_players - previous_players)
            / NULLIF(previous_players, 0), 2
        ) AS player_growth_pct,
        ROUND(
            100.0 * (total_hours - previous_hours)
            / NULLIF(previous_hours, 0), 2
        ) AS playtime_growth_pct
    FROM growth
    ORDER BY year_month
""").df().to_string(index=False))


# 2. Player engagement segmentation
print("\n2. PLAYER SEGMENTATION")

con.execute("""
    CREATE OR REPLACE TABLE player_segments AS
    WITH player_metrics AS (
        SELECT
            pid,
            SUM(hours_played) AS total_hours,
            COUNT(DISTINCT play_date) AS active_days,
            COUNT(DISTINCT steam_id) AS games_played,
            SUM(hours_played) /
                COUNT(DISTINCT play_date) AS hours_per_active_day
        FROM steam_playtime
        GROUP BY pid
    ),
    ranked_players AS (
        SELECT *,
            NTILE(4) OVER (
                ORDER BY hours_per_active_day, pid
            ) AS engagement_quartile
        FROM player_metrics
    )
    SELECT *,
        CASE engagement_quartile
            WHEN 1 THEN 'Casual'
            WHEN 2 THEN 'Regular'
            WHEN 3 THEN 'Engaged'
            WHEN 4 THEN 'Highly Engaged'
        END AS player_segment
    FROM ranked_players
""")

print(con.execute("""
    SELECT
        player_segment,
        COUNT(*) AS players,
        ROUND(AVG(total_hours), 2) AS avg_total_hours,
        ROUND(AVG(active_days), 2) AS avg_active_days,
        ROUND(AVG(games_played), 2) AS avg_games,
        ROUND(AVG(hours_per_active_day), 2) AS avg_daily_hours,
        ROUND(SUM(total_hours), 2) AS segment_hours
    FROM player_segments
    GROUP BY player_segment
    ORDER BY avg_daily_hours
""").df().to_string(index=False))


# 3. Engagement concentration
print("\n3. ENGAGEMENT CONCENTRATION")

print(con.execute("""
    SELECT
        player_segment,
        ROUND(SUM(total_hours), 2) AS total_hours,
        ROUND(
            100.0 * SUM(total_hours) /
            SUM(SUM(total_hours)) OVER (), 2
        ) AS playtime_share_pct
    FROM player_segments
    GROUP BY player_segment
    ORDER BY total_hours DESC
""").df().to_string(index=False))

con.close()

