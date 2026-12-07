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
data = data.sort_values("Date").reset_index(drop=True)

#calculate spread and find inverted days
data["Spread"] = data["10 Yr"] - data["2 Yr"]
data["Inverted"] = data["Spread"] < 0

#calculate inversion statistics
total = len(data)
inv = data["Inverted"].sum()
pct = inv / total * 100


#find inversion periods
periods = []
days = 0

for i in range(len(data)):
    if data.loc[i, "Inverted"]:
        if days == 0:
            start = data.loc[i, "Date"]
        end = data.loc[i, "Date"]
        days += 1

    elif days > 0:
        periods.append((start, end, days))
        days = 0

if days > 0:
    periods.append((start, end, days))


#printing results
print("Treasury yield curve inversions from 2020-25")
print("Total observations:", total)
print("Inverted days:", inv)
print("Percent inverted:", round(pct, 5), "%")
print("Number of inversion periods:", len(periods))
print("Minimum spread:", round(data["Spread"].min(), 5), "percentage points")

print("\nInversion periods:")

for start, end, days in periods:
    print(start.date(), "to", end.date(), "-", days, "observation days")

#finding longest inversion period from the data
longest = 0

for start, end, days in periods:
    if days > longest:
        longest = days
        long_start = start
        long_end = end

if longest > 0:
    print("Longest inversion:", longest, "observation days")
    print("From:", long_start.date(), "to", long_end.date())

#creating the graph
plt.figure(figsize=(12, 5))
plt.plot(data["Date"], data["Spread"], label="10Y - 2Y Spread")
plt.axhline(0, color="black", linestyle="--")

plt.title("Treasury Yield Curve Inversions (2020-2025)")
plt.xlabel("Date")
plt.ylabel("Yield Spread (Percentage Points)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()