# Steam Player Engagement & Retention Analytics

## Project Overview

An end-to-end gaming analytics project analysing 837,041 Steam gameplay records to understand player engagement, behavioural patterns, game preferences and observed player retention.

This project demonstrates how Python, SQL and Power BI can be used to transform gameplay telemetry into actionable insights for gaming product teams.

## Business Objectives

- Identify player engagement trends.
- Analyse game popularity and playtime distribution.
- Segment players based on engagement levels.
- Understand gameplay behaviour across different days and hours.
- Evaluate monthly player return patterns using cohort analysis.
- Develop data-driven recommendations for gaming product teams.

## Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas & NumPy | Data cleaning and feature engineering |
| SQL | Analytical queries |
| DuckDB | Database management |
| Power BI | Interactive dashboard development |
| VS Code | Development environment |
| GitHub | Project documentation and version control |

## Dataset

- **Source:** Open Play — University of Oxford
- **Dataset version:** 1.3.1
- **Platform:** Steam
- **Gameplay records:** 837,041
- **Participants:** 2,801
- **Unique games:** 5,876
- **Observation period:** November 2024 – October 2025

Dataset source: https://github.com/digital-wellbeing/open-play

The dataset represents a research participant sample rather than the entire Steam player population.

## Key Performance Indicators

| Metric | Value |
|---|---:|
| Total participants | 2,801 |
| Unique games | 5,876 |
| Total gameplay records | 837,041 |
| Total recorded playtime | 577,496.66 hours |
| Average gameplay record duration | 41.40 minutes |
| Average playtime per participant | 206.18 hours |
| Month 1 observed return rate | 89.17% |
| Month 3 observed return rate | 81.80% |

## Project Workflow

1. Data exploration
2. Data quality validation
3. Feature engineering
4. DuckDB database creation
5. SQL-based exploratory analysis
6. Player behaviour and segmentation
7. Cohort and retention analysis
8. Retention validation
9. Power BI dashboard development

## Dashboard

### 1. Engagement Overview

Analyses overall engagement, monthly activity trends, game popularity, hourly gameplay patterns and weekday versus weekend behaviour.

![Engagement Overview](screenshots/engagement_overview.png)

### 2. Player Behaviour & Segmentation

Segments participants into Casual, Regular, Engaged and Highly Engaged groups based on total observed playtime.

![Player Segmentation](screenshots/player_segmentation.png)

### 3. Cohort & Retention Analysis

Evaluates monthly observed return rates, cohort-level activity and eligible participant counts.

![Cohort Retention](screenshots/cohort_retention.png)

## Key Findings

- Highly engaged participants represent approximately 25% of the sample but contribute 54.56% of total recorded playtime.
- Average daily recorded playtime is 16.74% higher on weekends than weekdays.
- Marvel Rivals recorded the highest total playtime, exceeding 20,238 hours.
- Highly engaged participants played approximately 3.1 times as many distinct games as casual participants.
- Gameplay record starts peaked at 20:00 UTC.
- The weighted Month 1 observed return rate was 89.17%, declining to 81.80% by Month 3.
- Later cohort return rates may be affected by changes in participant observation coverage.

## Business Recommendations

- **Weekend engagement:** Test weekend events and promotional campaigns during periods of higher observed activity.
- **Player segmentation:** Develop and evaluate engagement strategies tailored to different player groups.
- **Game discovery:** Test personalised recommendations to encourage exploration of additional titles.
- **Retention monitoring:** Establish early engagement indicators to identify participants with declining activity.
- **Data quality:** Validate participant tracking coverage before interpreting inactivity as churn.

These recommendations represent hypotheses for further testing rather than proven causal relationships.

## Reproducing the Analysis

1. Clone or download this repository.
2. Install Python and the dependencies listed in requirements.txt.
3. Download the Open Play v1.3.1 dataset from the original source.
4. Place steam.csv.gz inside data/clean/.
5. Create the data/processed/ directory.
6. Run the Python scripts in numerical order from 01 to 09.
7. Open the Power BI report and configure its data source paths to the generated dashboard_data CSV files.

Raw participant data, processed participant-level data and the local DuckDB database are excluded from version control.

## Limitations

- The dataset represents a research sample, not the entire Steam ecosystem.
- First observed activity does not necessarily represent player acquisition.
- Missing subsequent activity does not necessarily indicate player churn.
- Observation periods vary across participants and cohorts.
- Gameplay timestamps are analysed in UTC.
- Player segments are based on total observed playtime and may be influenced by tracking duration.
- Gameplay records should not automatically be interpreted as independent gaming sessions.
- Public game-level statistics exclude games with fewer than five participants.
- Small retention counts and associated percentages are suppressed to reduce participant disclosure risks.
- Suppressed values are displayed as blanks rather than zeros.

## Skills Demonstrated

Data Cleaning | Exploratory Data Analysis | SQL | Python | Data Modelling | Player Segmentation | Cohort Analysis | Retention Analytics | Product Analytics | Power BI | Data Visualisation | Business Intelligence

## Data Source & Ethics

This project uses the Open Play v1.3.1 dataset.

Source: https://doi.org/10.5281/zenodo.17536656

The dataset is released under CC0 with a
supplemental No-Reidentification Clause.

No attempt has been made to identify participants.
Raw participant-level data is not redistributed
in this repository.