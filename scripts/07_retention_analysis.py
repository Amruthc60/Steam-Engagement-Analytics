
import duckdb
from pathlib import Path

base_path = Path(__file__).resolve().parent.parent
con = duckdb.connect(str(base_path / "steam_analytics.duckdb"))

con.execute("SET TimeZone = 'UTC'")

# Create monthly cohort retention table
con.execute("""
    CREATE OR REPLACE TABLE cohort_retention AS

    WITH player_activity AS (
        SELECT DISTINCT
            pid,
            DATE_TRUNC('month', play_date)::DATE
                AS activity_month
        FROM steam_playtime
    ),

    first_activity AS (
        SELECT
            pid,
            MIN(activity_month) AS cohort_month
        FROM player_activity
        GROUP BY pid
    ),

    cohort_activity AS (
        SELECT
            a.pid,
            f.cohort_month,
            a.activity_month,
            DATE_DIFF(
                'month',
                f.cohort_month,
                a.activity_month
            ) AS month_number
        FROM player_activity a
        JOIN first_activity f
            ON a.pid = f.pid
    ),

    cohort_sizes AS (
        SELECT
            cohort_month,
            COUNT(*) AS cohort_size
        FROM first_activity
        GROUP BY cohort_month
    ),

    retention AS (
        SELECT
            cohort_month,
            month_number,
            COUNT(DISTINCT pid) AS retained_players
        FROM cohort_activity
        GROUP BY cohort_month, month_number
    ),

    cohort_grid AS (
        SELECT
            c.cohort_month,
            c.cohort_size,
            m.month_number
        FROM cohort_sizes c
        CROSS JOIN range(0, 12) m(month_number)
        WHERE c.cohort_month >= DATE '2024-12-01'
          AND c.cohort_month
              + m.month_number * INTERVAL '1 month'
              <= DATE '2025-09-01'
    )

    SELECT
        g.cohort_month,
        g.month_number,
        g.cohort_size,
        COALESCE(r.retained_players, 0)
            AS retained_players,
        ROUND(
            100.0 * COALESCE(r.retained_players, 0)
            / g.cohort_size, 2
        ) AS retention_pct
    FROM cohort_grid g
    LEFT JOIN retention r
        ON g.cohort_month = r.cohort_month
        AND g.month_number = r.month_number
    ORDER BY g.cohort_month, g.month_number
""")

# Retrieve retention results
retention = con.execute("""
    SELECT *
    FROM cohort_retention
""").df()

# Create retention matrix
matrix = retention.pivot(
    index="cohort_month",
    columns="month_number",
    values="retention_pct"
)

print("\nCOHORT RETENTION MATRIX (%):")
print(matrix.round(1).to_string())

print("\nWEIGHTED MONTHLY RETENTION:")

print(con.execute("""
    SELECT
        month_number,
        SUM(cohort_size) AS eligible_players,
        SUM(retained_players) AS returning_players,
        ROUND(
            100.0 * SUM(retained_players)
            / SUM(cohort_size), 2
        ) AS retention_pct
    FROM cohort_retention
    GROUP BY month_number
    ORDER BY month_number
""").df().to_string(index=False))

con.close()

