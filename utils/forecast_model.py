import pandas as pd
from prophet import Prophet

# ==========================
# Load Dataset
# ==========================
df = pd.read_csv("data/cloud_usage.csv")

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# ==========================
# Aggregate Daily CO2e
# ==========================
daily = (
    df.groupby("date")["co2e"]
    .sum()
    .reset_index()
)

# Prophet format
daily.columns = ["ds", "y"]

# ==========================
# Train Prophet Model
# ==========================
model = Prophet()

model.fit(daily)

# ==========================
# Forecast Next 90 Days
# ==========================
future_df = model.make_future_dataframe(
    periods=90
)

forecast = model.predict(future_df)

# ==========================
# Save Forecast Output
# ==========================
forecast.to_csv(
    "data/forecast_output.csv",
    index=False
)

# ==========================
# Forecast Summary Metrics
# ==========================
current_emission = daily["y"].iloc[-1]

future_emission = forecast["yhat"].iloc[-1]

percentage_change = (
    (future_emission - current_emission)
    / current_emission
) * 100

# ==========================
# Display Results
# ==========================
print("\n===== GREENOPS AI FORECAST =====")

print(
    forecast[
        ["ds", "yhat", "yhat_lower", "yhat_upper"]
    ].tail()
)

print("\nForecast saved to data/forecast_output.csv")

print(
    f"\nCurrent CO2e: {current_emission:.2f}"
)

print(
    f"Predicted CO2e (90 Days): {future_emission:.2f}"
)

print(
    f"Projected Change: {percentage_change:.2f}%"
)

print("\n===============================")