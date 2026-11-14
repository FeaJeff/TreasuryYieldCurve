
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Find the project folder
folder = Path(__file__).resolve().parent.parent

# Load both CSV files
data1 = pd.read_csv(folder / "Data" / "yield-curve-rates-1990-2024.csv")
data2 = pd.read_csv(folder / "Data" / "daily-treasury-rates(1).csv")

# Combine datasets
data = pd.concat([data1, data2], ignore_index=True)
data.columns = data.columns.str.strip()

# Clean and organize data
data["Date"] = pd.to_datetime(data["Date"])
data["2 Yr"] = pd.to_numeric(data["2 Yr"], errors="coerce")
data["10 Yr"] = pd.to_numeric(data["10 Yr"], errors="coerce")

data = data[["Date", "2 Yr", "10 Yr"]].dropna()
data = data[(data["Date"].dt.year >= 2020) &
            (data["Date"].dt.year <= 2025)]

data = data.drop_duplicates(subset="Date")
data = data.sort_values("Date").reset_index(drop=True)

# Calculate the 10-year minus 2-year yield spread
data["Spread"] = data["10 Yr"] - data["2 Yr"]

# Identify inverted days (negative spread)
data["Inverted"] = data["Spread"] < 0

# Calculate inversion statistics
total_days = len(data)
inverted_days = data["Inverted"].sum()
percent = inverted_days / total_days * 100

# Find individual inversion periods
periods = []
start = None
days = 0

for i in range(len(data)):
    if data.loc[i, "Inverted"]:
        if start is None:
            start = data.loc[i, "Date"]
        end = data.loc[i, "Date"]
        days += 1
    elif start is not None:
        periods.append((start, end, days))
        start = None
        days = 0

if start is not None:
    periods.append((start, end, days))

# Print results
print("TREASURY YIELD CURVE INVERSIONS (2020-2025)")
print("Total observations:", total_days)
print("Inverted days:", inverted_days)
print("Percent inverted:", round(percent, 2), "%")
print("Number of inversion periods:", len(periods))
print("Minimum spread:", round(data["Spread"].min(), 2),
      "percentage points")

print("\nInversion Periods:")
for start, end, days in periods:
    print(start.date(), "to", end.date(), "-", days, "observation days")

if periods:
    longest = max(periods, key=lambda x: x[2])
    print("\nLongest inversion:", longest[2], "observation days")
    print("From:", longest[0].date(), "to:", longest[1].date())

# Create graph
plt.figure(figsize=(12, 5))
plt.plot(data["Date"], data["Spread"], label="10Y - 2Y Spread")
plt.axhline(0, color="black", linestyle="--")

plt.fill_between(data["Date"], data["Spread"], 0, where=data["Inverted"], color="red", alpha=0.3, label="Inverted")

plt.title("Treasury Yield Curve Inversions (2020-2025)")
plt.xlabel("Date")
plt.ylabel("Yield Spread (Percentage Points)")
plt.legend()
plt.grid(True)
plt.tight_layout()

# Save graph
plt.savefig(folder / "Q3_inversions.png", dpi=200)
plt.show()
