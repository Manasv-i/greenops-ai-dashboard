# 🌿 GreenOps AI Dashboard

> Predict, Optimize and Reduce Cloud Carbon Footprint  
> Built for the **Xebia Sustainability Hackathon**

---

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Ensure your data file exists at:
#    data/cloud_usage.csv
#    (A sample dataset is already included)

# 3. Launch the dashboard
streamlit run dashboard.py
```

The app will open at **http://localhost:8501**

---

## 📁 Project Structure

```
greenops/
├── dashboard.py          # Main Streamlit app (single file)
├── requirements.txt      # Python dependencies
├── README.md             # This file
└── data/
    └── cloud_usage.csv   # Cloud usage dataset
```

---

## 📊 Dataset Schema

| Column           | Type    | Description                          |
|------------------|---------|--------------------------------------|
| date             | date    | Record date (YYYY-MM-DD)             |
| provider         | string  | Cloud provider (AWS / Azure)         |
| region           | string  | Cloud region                         |
| project          | string  | Project name                         |
| service          | string  | Cloud service type                   |
| cost             | float   | Cost in USD                          |
| vm_count         | int     | Number of VMs / instances            |
| cpu_utilization  | float   | Average CPU utilization (%)          |
| storage_gb       | float   | Storage consumed (GB)                |
| energy_kwh       | float   | Energy consumed (kWh)                |
| co2e             | float   | Carbon emissions (kg CO₂e)           |

---

## ✨ Features

- **KPI Cards** – Total CO₂e, Cloud Spend, Carbon Intensity, Green Score (A–F)
- **Trend Charts** – Carbon & cost over time, split by provider
- **Regional Breakdown** – Bar chart of emissions by region
- **Service Pie** – Cost distribution across cloud services
- **Project Ranking** – Sustainability leaderboard
- **Provider Comparison** – AWS vs Azure grouped bar chart
- **Executive Insights** – Auto-generated, data-driven summaries
- **AI Alerts** – Rule-based sustainability warnings
- **Sidebar Filters** – Date range, provider, region, project, service

---

## 🎨 Design

- Dark analytics theme (#0a0e1a background)
- Accent colors: Green `#00d97e`, Blue `#3b82f6`, Cyan `#06b6d4`
- Syne + JetBrains Mono typography
- All charts via Plotly (dark theme)
