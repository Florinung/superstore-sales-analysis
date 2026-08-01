# Superstore Sales & Profit Analysis

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://florinu-superstore.streamlit.app/)

**Live dashboard:** https://florinu-superstore.streamlit.app/

## Dashboard Preview
![Superstore dashboard preview](Preview.png)

## Project Overview
Exploratory Data Analysis and an interactive **Streamlit dashboard** for a global retail Superstore dataset containing over 51,000 transactions across multiple markets, regions, product categories, and customer segments.

## Interactive Dashboard
An interactive dashboard built with Streamlit lets you filter the data by year, market, region and category, and explore sales, profit and profit margin across every dimension in real time.

- `app.py` — dashboard layout, filters and KPIs
- `charts.py` — all chart functions
- `Superstore Sales analysis.ipynb` — original exploratory analysis (Jupyter)

### Run it locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Objectives
- Analyze sales performance and profitability across categories, markets, and regions
- Identify profitable and unprofitable product segments
- Examine the impact of discounts on profitability
- Explore customer segment behavior and efficiency
- Analyze sales and profit trends over time

## Tools & Technologies
- Python
- Pandas
- Matplotlib
- Streamlit
- Jupyter Notebook

## Key Findings
- Overall profit margin of 11.62% across 12.6M in total sales
- Technology is the most profitable category (13.99% margin)
- Tables sub-category generates negative profit (-8.47% margin)
- Canada achieves the highest market margin (26.62%) despite lowest sales volume
- Southeast Asia underperforms with only 2.02% margin despite high sales volume
- Central is the top-performing region, leading in both sales (2.82M) and profit (311K)
- Higher discounts are associated with lower profit: beyond roughly 25% discount, the average order becomes unprofitable

## Dataset
Global Superstore retail dataset with 51,290 records and 21 features including order details, customer segments, product categories, and financial metrics.
