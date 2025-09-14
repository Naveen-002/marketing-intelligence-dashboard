# Marketing Intelligence Dashboard

A comprehensive dashboard for analyzing marketing performance and business outcomes.

## Features

### Overview
- Daily spend vs revenue trends
- ROAS analysis by platform
- Campaign performance analysis
- Key performance indicators

### Platforms
- Spend distribution across Facebook, Google, and TikTok
- Platform efficiency comparison
- Performance metrics by platform

### Tactics
- Analysis by marketing tactic (ASC, Prospecting, Display, etc.)
- ROAS comparison across tactics
- Tactic performance optimization

### Geography
- State-level performance analysis
- Regional spend and ROAS insights

### Attribution Analysis
- Attributed vs total revenue comparison
- Attribution rate calculation
- Marketing contribution analysis

### Insights & Recommendations
- Comprehensive performance analysis
- Strategic recommendations
- Performance benchmarking
- Data-driven insights

## Key Metrics

- **ROAS**: Return on ad spend
- **CTR**: Click-through rate
- **CPC**: Cost per click
- **CAC**: Customer acquisition cost
- **AOV**: Average order value
- **Conversion Rate**: Click to conversion rate
- **Attribution Rate**: % of total revenue attributed to marketing

## Data

- Facebook.csv - Facebook campaign data
- Google.csv - Google Ads data
- TikTok.csv - TikTok campaign data
- business.csv - Daily business performance

## How to run

1. Install packages:
```bash
pip install streamlit pandas plotly numpy
```

2. Run dashboard:
```bash
streamlit run marketing_dashboard.py
```

3. Open browser to `http://localhost:8501`

## Features

- **Advanced Filtering**: Date range, platform, state, and tactic filtering
- **Interactive Charts**: Plotly-powered visualizations
- **Data Export**: Download filtered data as CSV
- **Comprehensive Analysis**: 6 different analysis tabs
- **Business Intelligence**: Strategic insights and recommendations
- **Performance Benchmarking**: ROAS thresholds and performance indicators

## Tech

- Streamlit for the web interface
- Plotly for charts
- Pandas for data processing

## Deployment

Can be deployed to Streamlit Cloud, Heroku, or run locally.
