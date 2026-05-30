import pandas as pd
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

# Load Dataset
df = pd.read_csv("data/Sample - Superstore.csv", encoding="latin1")

# Convert Date
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Remove duplicates
df.drop_duplicates(inplace=True)

# Sort data
df = df.sort_values("Order Date")

# Feature Engineering
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
df["Day"] = df["Order Date"].dt.day
df["Weekday"] = df["Order Date"].dt.weekday
df["Quarter"] = df["Order Date"].dt.quarter

# Features and Target
X = df[["Year","Month","Day","Weekday","Quarter"]]
y = df["Sales"]

# Time Based Split
split = int(len(df)*0.8)

X_train = X[:split]
X_test = X[split:]

y_train = y[:split]
y_test = y[split:]

# Model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train,y_train)

# Predictions
predictions = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test,predictions)
rmse = mean_squared_error(
    y_test,
    predictions
) ** 0.5

r2 = r2_score(y_test,predictions)

print("\nMODEL PERFORMANCE")
print("-------------------")
print("MAE :", round(mae,2))
print("RMSE:", round(rmse,2))
print("R2  :", round(r2,2))

# Future Forecast
last_date = df["Order Date"].max()

future_dates = pd.date_range(
    start=last_date,
    periods=30
)

future = pd.DataFrame()

future["Order Date"] = future_dates

future["Year"] = future["Order Date"].dt.year
future["Month"] = future["Order Date"].dt.month
future["Day"] = future["Order Date"].dt.day
future["Weekday"] = future["Order Date"].dt.weekday
future["Quarter"] = future["Order Date"].dt.quarter

future["Forecasted Sales"] = model.predict(
    future[["Year","Month","Day","Weekday","Quarter"]]
)

# Save Forecast
future.to_csv(
    "outputs/forecast.csv",
    index=False
)

# Historical Sales
daily_sales = (
    df.groupby("Order Date")["Sales"]
    .sum()
    .reset_index()
)

# Plot
plt.figure(figsize=(12,6))

plt.plot(
    daily_sales["Order Date"],
    daily_sales["Sales"],
    label="Historical Sales"
)

plt.plot(
    future["Order Date"],
    future["Forecasted Sales"],
    label="Forecast"
)

plt.xlabel("Date")
plt.ylabel("Sales")
plt.title("Sales Forecasting System")
plt.legend()

plt.savefig(
    "outputs/sales_forecast.png"
)

plt.show()

print("\nForecast saved!")
print("outputs/forecast.csv")
print("outputs/sales_forecast.png")