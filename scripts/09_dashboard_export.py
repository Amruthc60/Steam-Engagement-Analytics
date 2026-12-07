
import duckdb
from pathlib import Path

base_path = Path(__file__).resolve().parent.parent
con = duckdb.connect(str(base_path / "steam_analytics.duckdb"))

con.execute("SET TimeZone = 'UTC'")

output = base_path / "dashboard_data"
output.mkdir(exist_ok=True)

queries = {

    "engagement_kpis": """
        SELECT
            COUNT(DISTINCT pid) AS total_players,
            COUNT(DISTINCT steam_id) AS total_games,
            COUNT(*) AS gameplay_records,
            ROUND(SUM(hours_played), 2) AS total_hours,
            ROUND(AVG(minutes), 2) AS avg_duration_minutes,
            ROUND(SUM(hours_played) /
                COUNT(DISTINCT pid), 2) AS hours_per_player
        FROM steam_playtime
    """,

    "monthly_engagement": """
        SELECT
            year_month,
            COUNT(DISTINCT pid) AS active_players,
            COUNT(*) AS gameplay_records,
            ROUND(SUM(hours_played), 2) AS total_hours
        FROM steam_playtime
        GROUP BY year_month
        HAVING COUNT(DISTINCT pid) >= 5
        ORDER BY year_month
    """,

    "game_engagement": """
        SELECT
            steam_id,
            COUNT(DISTINCT pid) AS unique_players,
            COUNT(*) AS gameplay_records,
            ROUND(SUM(hours_played), 2) AS total_hours
        FROM steam_playtime
        GROUP BY steam_id
        HAVING COUNT(DISTINCT pid) >= 5
        ORDER BY total_hours DESC
    """,

    "hourly_engagement": """
        SELECT
            start_hour_utc,
            COUNT(*) AS gameplay_records,
            ROUND(SUM(hours_played), 2) AS total_hours
        FROM steam_playtime
        GROUP BY start_hour_utc
        HAVING COUNT(DISTINCT pid) >= 5
        ORDER BY start_hour_utc
    """,

    "weekly_engagement": """
        SELECT
            day_of_week,
            COUNT(DISTINCT play_date) AS observed_days,
            COUNT(*) AS gameplay_records,
            ROUND(SUM(hours_played), 2) AS total_hours,
            ROUND(SUM(hours_played) /
                COUNT(DISTINCT play_date), 2) AS hours_per_day
        FROM steam_playtime
        GROUP BY day_of_week
        HAVING COUNT(DISTINCT pid) >= 5
    """,

    "duration_distribution": """
        SELECT
            duration_category,
            COUNT(*) AS gameplay_records,
            ROUND(SUM(hours_played), 2) AS total_hours
        FROM steam_playtime
        GROUP BY duration_category
        HAVING COUNT(DISTINCT pid) >= 5
    """,

    "player_segmentation": """
        SELECT
            player_segment,
            engagement_quartile,
            COUNT(*) AS players,
            ROUND(AVG(total_hours), 2) AS avg_total_hours,
            ROUND(AVG(active_days), 2) AS avg_active_days,
            ROUND(AVG(games_played), 2) AS avg_games,
            ROUND(AVG(hours_per_active_day), 2) AS avg_daily_hours,
            ROUND(SUM(total_hours), 2) AS segment_hours,
            ROUND(100.0 * SUM(total_hours) /
                SUM(SUM(total_hours)) OVER (), 2)
                AS playtime_share_pct
        FROM player_segments
        GROUP BY player_segment, engagement_quartile
        ORDER BY engagement_quartile
    """,

    "cohort_retention": """
        SELECT
            cohort_month,
            month_number,
            cohort_size,
            CASE
                WHEN retained_players < 5
                  OR cohort_size - retained_players < 5
                THEN NULL
                ELSE retained_players
            END AS retained_players,
            CASE
                WHEN retained_players < 5
                  OR cohort_size - retained_players < 5
                THEN NULL
                ELSE retention_pct
            END AS retention_pct
        FROM cohort_retention
        ORDER BY cohort_month, month_number
    """,

    "weighted_retention": """
        SELECT
            month_number,
            SUM(cohort_size) AS eligible_players,
            CASE
                WHEN SUM(retained_players) < 5
                  OR SUM(cohort_size - retained_players) < 5
                  OR COUNT(*) FILTER (
                      WHERE retained_players < 5
                         OR cohort_size - retained_players < 5
                  ) > 0
                THEN NULL
                ELSE SUM(retained_players)
            END AS returning_players,
            CASE
                WHEN SUM(retained_players) < 5
                  OR SUM(cohort_size - retained_players) < 5
                  OR COUNT(*) FILTER (
                      WHERE retained_players < 5
                         OR cohort_size - retained_players < 5
                  ) > 0
                THEN NULL
                ELSE ROUND(
                    100.0 * SUM(retained_players) /
                    SUM(cohort_size), 2
                )
            END AS retention_pct
        FROM cohort_retention
        GROUP BY month_number
        ORDER BY month_number
    """
}

for name, query in queries.items():
    df = con.execute(query).df()
    df.to_csv(output / f"{name}.csv", index=False)
    print(f"Exported: {name}.csv | Rows: {len(df)}")

con.close()

print("\nAll dashboard files exported successfully!")
