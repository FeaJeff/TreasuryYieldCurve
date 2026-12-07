import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
from pathlib import Path

#find project folder
folder = Path(__file__).resolve().parent.parent

#load both CSV files
data1 = pd.read_csv(folder / "Data" / "yield-curve-rates-1990-2024.csv")
data2 = pd.read_csv(folder / "Data" / "daily-treasury-rates(1).csv")

#combine datasets
data = pd.concat([data1, data2], ignore_index=True)

#organize data, drop unavailable dates,
data["Date"] = pd.to_datetime(data["Date"])
data = data[["Date", "2 Yr", "10 Yr"]].dropna()
data = data[data["Date"].dt.year >= 2020]
data = data[data["Date"].dt.year <= 2025]
data = data.sort_values("Date")

#calculate spread and future change
data["Spread"] = data["10 Yr"] - data["2 Yr"]
data["Change"] = data["Spread"].shift(-1) - data["Spread"]
#drop unavailable entries with dropna()
data = data.dropna()
#linear regression through linregress() , sl = slope, b = intercept, r = R, p = P-value
x = data["Spread"]
y = data["Change"]
sl, b, r, p, e = linregress(x, y)

#printing results
print("Treasury yield spread predictability from 2020-25")
print("Total observations:", len(data))
print("Average spread:", round(x.mean(), 5))
print("Average change:", round(y.mean(), 5))

print("\nSlope:", round(sl, 5))
print("Intercept:", round(b, 5))
print("Correlation:", round(r, 5))
print("R^2:", round(r**2, 5))
print("P value:", p)

#creating the graph
plt.figure(figsize=(12, 5))
plt.scatter(x, y, alpha=0.4, label="Observations")

#calculating regression line
linereg = sl*x + b

plt.plot(x, linereg, color="red", label="Regression")
plt.axhline(0, color="black", linestyle="--")

plt.title("Treasury Yield Spread Predictability (2020-2025)")
plt.xlabel("Current Spread (Percentage Points)")
plt.ylabel("Next Daily Spread Change (Percentage Points)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()