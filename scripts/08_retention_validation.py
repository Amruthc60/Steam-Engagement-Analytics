
import duckdb
from pathlib import Path

base_path = Path(__file__).resolve().parent.parent
con = duckdb.connect(str(base_path / "steam_analytics.duckdb"))

print("\nLAST OBSERVED ACTIVITY BY COHORT:")

print(con.execute("""
    WITH player_lifecycle AS (
        SELECT
            pid,
            MIN(play_date) AS first_seen,
            MAX(play_date) AS last_seen,
            COUNT(DISTINCT play_date) AS active_days
        FROM steam_playtime
        GROUP BY pid
    )
    SELECT
        STRFTIME(first_seen, '%Y-%m') AS cohort_month,
        STRFTIME(last_seen, '%Y-%m') AS last_active_month,
        COUNT(*) AS players
    FROM player_lifecycle
    WHERE STRFTIME(first_seen, '%Y-%m')
        IN ('2024-12', '2025-01')
    GROUP BY 1, 2
    ORDER BY 1, 2
""").df().to_string(index=False))

con.close()

