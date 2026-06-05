# 🌱 GreenOps AI Dashboard

An AI-powered sustainability platform that helps organizations monitor, forecast, and optimize cloud carbon emissions across AWS and Azure environments.

## 🚀 Problem Statement

Modern organizations struggle to connect cloud infrastructure usage with sustainability goals due to:

- Decentralized cloud consumption data
- Manual ESG reporting
- Lack of predictive insights
- Limited visibility into carbon-heavy workloads

GreenOps AI addresses these challenges through real-time monitoring, AI forecasting, optimization recommendations, and sustainability scoring.

---

## ✨ Features

### 📊 Executive Dashboard

- Total Carbon Emissions (CO2e)
- Cloud Cost Analysis
- Carbon Intensity Tracking
- Sustainability Rankings
- Regional Emission Insights

### 🤖 AI Carbon Forecasting

- Historical CO2e analysis
- 90-day carbon emission prediction
- Time-series forecasting using Prophet
- Emission trend analysis

### 💡 Optimization Engine

Actionable recommendations such as:

- Rightsizing underutilized VMs
- Optimizing storage usage
- Migrating workloads to greener regions
- Reducing cloud costs and carbon footprint

### 🟢 Green Score

Applications receive sustainability grades:

| Score | Grade |
|---------|---------|
| 90-100 | A |
| 80-89 | B |
| 70-79 | C |
| 60-69 | D |
| <60 | F |

### 🔄 What-If Simulator

Evaluate sustainability impact before deployment:

- VM reduction scenarios
- Region migration analysis
- Carbon savings estimation
- Cost reduction projections

### 💬 AI Sustainability Assistant

Chat-based assistant that helps users:

- Understand emission trends
- Interpret Green Scores
- Explore optimization opportunities
- Receive sustainability guidance

---

## 🏗️ Tech Stack

### Frontend

- Streamlit

### Data Processing

- Pandas
- NumPy

### AI / Forecasting

- Prophet
- Time Series Forecasting

### Visualization

- Plotly

### Cloud Simulation

- AWS Usage Data
- Azure Usage Data
- Carbon Intensity Factors

---

## 📁 Project Structure

```text
greenops-ai-dashboard/
│
├── app.py
│
├── data/
│   ├── cloud_usage.csv
│   └── forecast_output.csv
│
├── utils/
│   ├── data_generator.py
│   └── forecast_model.py
│
├── greenops_v2.zip
│
└── README.md
```

---

## 📈 AI Forecasting

The forecasting module:

1. Generates historical cloud usage data
2. Calculates carbon emissions (CO2e)
3. Aggregates daily emissions
4. Trains a Prophet time-series model
5. Predicts emissions for the next 90 days

Output:

- Current CO2e
- Predicted CO2e
- Percentage change
- Forecast dataset

---

## 🌍 Carbon Calculation

Carbon emissions are estimated using regional carbon intensity factors.

Formula:

```text
CO2e = Energy Consumption (kWh) × Carbon Factor
```

Example Carbon Factors:

| Region | Carbon Factor |
|----------|----------|
| us-east-1 | 0.45 |
| eu-north-1 | 0.12 |
| ap-south-1 | 0.62 |
| ap-southeast-1 | 0.39 |

---

## 🎯 Expected Impact

- Reduce cloud carbon footprint
- Improve ESG visibility
- Enable proactive sustainability decisions
- Lower cloud operating costs
- Promote GreenOps adoption

---

## 👥 Team

GreenOps AI Hackathon Team

Built as a prototype to demonstrate how AI can operationalize sustainability within cloud-native environments.

---

## 📜 License

For educational and hackathon demonstration purposes.
