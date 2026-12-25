# Weather Risk Advisor
Daily weather risk scores for 50 cities, built on Databricks Free Edition
using the AccuWeather sample data (July 2024).

## What it does
- Bronze → Silver → Gold pipeline with metric units
- Orchestrated by a Databricks Job
- AI/BI dashboard
- AI agent (GPT OSS 120B) using a Unity Catalog function

## Risk score (0-3)
One point each: RealFeel ≥ 40 °C, rain ≥ 64.5 mm, gusts ≥ 50 km/h

## Future work
Deploy the chat app, add CI/CD with GitHub Actions