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

#organizing data
data["Date"] = pd.to_datetime(data["Date"])
data = data[data["Date"].dt.year >= 2020]
data = data[data["Date"].dt.year <= 2025]
data = data.sort_values("Date")

#maturities and lengths in years
mat = ["1 Mo", "2 Mo", "3 Mo", "6 Mo", "1 Yr", "2 Yr", "3 Yr", "5 Yr", "7 Yr", "10 Yr", "20 Yr", "30 Yr"]
yrs = [1/12, 2/12, 3/12, 6/12, 1, 2, 3, 5, 7, 10, 20, 30]

#calculating daily yield changes and volatility through st. dev. and performing linear regression
#*100 to convert to basis points
change = data[mat].diff() 
change = change * 100
#finding volatility through .std()
vol = change.std()

#linear regression through linregress() , sl = slope, b = intercept, r = R, p = P-value
sl, b, r, p, e = linregress(yrs, vol)

#printing results
print("Treasury yield volatlity from 2020-25")
print("Total observations:", len(change))

for m in mat:
    print(m, ":", round(vol[m], 5), "bp")

print("\nHighest volatility:", vol.idxmax())
print("Lowest volatility:", vol.idxmin())
print("Slope:", round(sl, 5))
print("Intercept:", round(b, 5))
print("R^2:", round(r**2, 5))
print("P-value:", p)

#creating the bar graph
plt.figure(figsize=(12, 5))
plt.bar(mat, vol)
plt.title("Treasury Yield Volatility (2020-2025)")
plt.xlabel("Maturity")
plt.ylabel("Volatility (basis points)")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig(folder / "Q1_volatility.png", dpi=200)
plt.show()

#creating the regression graph
plt.figure(figsize=(12, 5))
plt.scatter(yrs, vol, label="Volatility")

linereg = []

for x in yrs:
    linereg.append(sl*x + b)

plt.plot(yrs, linereg, color="red", label="Regression")

plt.title("Maturity vs yield volatility")
plt.xlabel("Maturity (years)")
plt.ylabel("Volatility (basis Points)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()