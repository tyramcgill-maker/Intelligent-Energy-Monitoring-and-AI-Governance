
# ⚡ Intelligent Energy Monitoring & AI Governance

### Data Engineering | Generative AI | Responsible AI

**Developed by Tyra McGill**  
B.S. Data Analytics Student | Southern New Hampshire University

## Project Overview

An end-to-end energy monitoring system that collects real-world electricity demand data, processes and validates records, detects statistical anomalies, and integrates a locally hosted large language model with AI governance safeguards.

This project combines data engineering, energy analytics, automated testing, generative AI, and interactive business intelligence.

## Project Objectives

- Automate energy data ingestion through an external API.
- Develop a reusable ETL pipeline.
- Maintain an incrementally updated SQL database.
- Identify unusual electricity demand patterns.
- Integrate a local large language model.
- Implement AI governance safeguards and human oversight.
- Maintain core monitoring functionality during AI failures.
- Communicate findings through an interactive dashboard.

## Technologies Used

| Technology | Application |
|---|---|
| Python | Data engineering and automation |
| Pandas | Data transformation and validation |
| SQL | Energy demand analysis |
| SQLite | Database management |
| EIA API | Real-world energy data ingestion |
| Ollama | Local AI model hosting |
| Qwen2.5 1.5B | Generative AI integration |
| Plotly | Interactive data visualization |
| HTML & CSS | Dashboard development |
| unittest.mock | AI response simulation |
| VS Code | Development environment |
| Git & GitHub | Version control |

## System Architecture

EIA API
→ Raw JSON Data
→ Python ETL Pipeline
→ SQLite Database
→ Statistical Anomaly Detection
→ Rule-Based Monitoring Agent
→ Local Generative AI
→ Governance Validation
→ Interactive Dashboard

## Data Engineering

The pipeline retrieves hourly ERCOT electricity demand
records from the U.S. Energy Information Administration.

Data processing includes:

- Data type conversion
- Missing value detection
- Duplicate record removal
- Timestamp validation
- Incremental database loading
- Primary key enforcement
- Automated execution and error handling

## Statistical Monitoring

The monitoring system uses Z-score analysis to identify
unusual electricity demand observations.

Recent observations are compared against historical
hourly baselines using an experimental threshold of
±2.5 standard deviations.

Insufficient historical data is flagged separately.

## Generative AI Integration

A locally hosted Qwen2.5 language model communicates
with Python through the Ollama API.

The model generates natural-language explanations of
monitoring results without controlling statistical
calculations or operational decisions.

## AI Governance Case Study

During human review, the language model generated
unsupported conclusions about overall grid operations
and incorrectly attributed the analysis to the grid operator.

Although the response passed initial automated checks,
it exceeded the available evidence.

Corrective actions included:

1. Identifying unsupported AI claims.
2. Refining prompt instructions.
3. Implementing programmatic output filtering.
4. Adding regression tests.
5. Rejecting noncompliant AI responses.
6. Implementing a governance fallback mechanism.

When AI insights are rejected or unavailable, the
dashboard continues displaying statistical monitoring
results without the rejected explanation.

Human oversight remains required.

## Automated Testing

| Test Category | Passed |
|---|---:|
| Monitoring Agent | 5/5 |
| Generative AI Guardrails | 7/7 |
| Dashboard Integration | 4/4 |
| Total | 16/16 |

The tests cover decision consistency, invalid responses,
connection failures, unsupported claims, incorrect
attribution, missing reports, and stale information.

## Sample Monitoring Results

December 16, 2026 dashboard snapshot:

| Metric | Result |
|---|---:|
| Database Records | 171 |
| Average Hourly Demand | 53,390 MWh |
| Peak Hourly Demand | 64,600 MWh |
| Recent Observations Reviewed | 24 |
| Detected Anomalies | 0 |
| Insufficient Baseline | 0 |

Results change when the pipeline retrieves new data.

## Interactive Dashboard

The dashboard includes:

- Electricity demand performance indicators
- Historical demand trends
- Average hourly demand
- Statistical anomaly monitoring
- Monitoring agent recommendations
- Generative AI insights
- Governance fallback status

### Dashboard Preview

#### Dashboard Overview
![Dashboard Overview](08%20Documentation/Screenshots/dashboard_overview.png)

#### Electricity Demand Analysis
![Demand Analysis](08%20Documentation/Screenshots/demand_analysis.png)

#### Anomaly Detection
![Anomaly Monitoring](08%20Documentation/Screenshots/anomaly_monitoring.png)

#### Generative AI & Governance
![AI Governance](08%20Documentation/Screenshots/ai_governance.png)

## Installation

Create and activate a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Obtain a free EIA API key:

https://www.eia.gov/opendata/

Create a local configuration file from `.env.example`
and insert your private API key.

For optional generative AI functionality, install
Ollama, start the application, and download Qwen:

```bash
ollama pull qwen2.5:1.5b
```

## Run the Pipeline

```bash
python run_pipeline.py
```

On macOS, open the generated dashboard:

```bash
open "07 Visualizations/energy_dashboard.html"
```

## Security and Responsible AI

- Private credentials excluded from version control.
- Read-only database access for monitoring and reporting.
- Automated data quality validation.
- AI decision consistency checks.
- Programmatic output filtering.
- Human-in-the-loop review requirements.
- Graceful degradation during AI failures.
- Outdated AI report filtering.

## Limitations

This project is an educational prototype and is not
intended for operational grid management.

The historical baseline is limited, statistical
thresholds are experimental, and phrase-based AI
guardrails cannot detect every unsupported statement.

The absence of detected anomalies does not establish
electrical grid safety or reliability.

Pipeline execution is automated but not yet scheduled.

## Future Enhancements

- Cloud deployment
- Scheduled data ingestion
- Expanded historical datasets
- Renewable energy generation analysis
- Advanced anomaly detection models
- Structured governance audit logs
- Continuous integration and automated deployment

## Data Source

U.S. Energy Information Administration (EIA)

https://www.eia.gov/opendata/

## Author

**Tyra McGill**

Data Analytics Student | Aspiring Data Engineer

Interests: Data Engineering, Artificial Intelligence,
Energy Analytics, Automation, and AI Governance.
