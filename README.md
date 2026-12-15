# TreasuryYieldCurve

Team Name and Names of the Contributors (sub-task-1)
Team Name: Yield Curve
Contributors: Jefferson Feaganes

Objective and Motivation: (sub-task-2)

Objective: Analyze U.S. Treasury yield curve behavior using Python and statistical methods to investigate volatility, inversions, predictability
Dataset: Department of the Treasury - Interest Rate Statistics - Daily Treasury Yield Curve Rates - https://catalog.data.gov/dataset/interest-rate-statistics-daily-treasury-yield-curve-rates?from_hint=eyJxIjoiIiwic29ydCI6InJlbGV2YW5jZSJ9
Daily Treasury Rates | U.S. Department of the Treasury - https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value=2026
Variables: Date and Treasury yields from 1-month to 30-year maturities.

The two csv files combined and filtered for 2020-2025 include 1500 daily yield curve observations.

Research Questions:

Q1: How does yield volatility vary by maturity?

Q2: Can the 10Year – 2Year spread predict future spread changes?

Q3: How frequent / long were yield curve inversions from 2020 – 2025?

Motivation: Apply computational and statistical methods to financial data to better understand interest rate behavior.

Introduction/Context of project: 

The Treasury yield curve represents interest rates across different maturities. An inversion occurs when short-term yields exceed long-term yields. This project uses the 10Year – 2Year spread to identify inversions and examine changes in interest rates. I was interested in this dataset because I'm a engineering and quantitative finance dual major and was interested in selecting a project that would blend both of them.

Implementation Details: (sub-task-3 and sub-task-4)

All scripts will use pandas to import and combine the 2 datasets. The data will then be filtered for the proper date range of 2020 to 2025. SciPy will be used for linear regression analysis and Matplotlib will be used for plotting.

Question 1: Volatility vs. Maturity: Calculate daily yield changes and standard deviations using pandas and NumPy for volatility. SciPy linear regression to compare volatility across maturities. Results plotted with a bar chart and trendline for volatility across maturities and linear regression, respectively.

Question 2: Spread Predictability: Calculate the 10Year – 2Year spread and daily changes using pandas. SciPy linear regression to find R^2 and P-values of a relationship. Results plotted with a scatterplot and regression line.

Question 3: Yield Curve Inversions: Calculate the 10Year – 2Year spread using pandas and identify negative periods with a simple if less than zero loop. Measure inversion frequency and duration. Results plotted with a time-series graph highlighting inversions.

Results (Answers to the Questions): (sub-task-6)

Question 1, Volatility v. maturity:
Treasury yield volatlity from 2020-25
Total observations: 1500
1 Mo : 5.94076 bp
2 Mo : 3.39048 bp
3 Mo : 3.58892 bp
6 Mo : 3.65983 bp
1 Yr : 5.03641 bp
2 Yr : 6.32398 bp
3 Yr : 6.45506 bp
5 Yr : 6.46536 bp
7 Yr : 6.41282 bp
10 Yr : 6.08807 bp
20 Yr : 5.83627 bp
30 Yr : 5.76307 bp

Highest volatility: 5 Yr
Lowest volatility: 2 Mo
Slope: 0.04223
Intercept: 5.13539
R^2: 0.11005
P-value: 0.29215073487467286

<img width="2400" height="1000" alt="image" src="https://github.com/user-attachments/assets/5b740989-2420-45b6-8fbf-415203191c40" />

<img width="2400" height="1000" alt="image" src="https://github.com/user-attachments/assets/be0df2b1-1de1-4032-b26f-cb3963645b4c" />


Question 2, Spread preditability:

Total observations: 1499
Average spread: 0.22381
Average change: 0.00027

Slope: -0.00211
Intercept: 0.00075
Correlation: -0.03112
R^2: 0.00097
P-value: 0.22853351070803132

<img width="2400" height="1000" alt="image" src="https://github.com/user-attachments/assets/4d4dbb67-a4a4-4b6a-833d-3b4331251310" />


Question 3, Inversions:

From 2020-25, the yield curve was inverted on 541 of 1500 observed days, across 4 inversion periods. The longest lasted 537 observation days, from July 6 2022 to August 26 2024. The minimum spread was −1.08 percentage points.

<img width="2400" height="1000" alt="image" src="https://github.com/user-attachments/assets/1d6bde65-50f2-4d12-ad4c-1a888c08e9a6" />


In conclusion, yield curve inversions were concentrated in 2022–24, with one prolonged inversion accounting for pretty much all inverted days.

Conclusions: (sub-task-7)

Q1: Yield volatility was highest for intermediate maturities. The linear relationship between maturity and volatility was not statistically significant with a R^2 of 0.11005 and a P-value of 0.29215073487467286. Further analysis could use nonlinear or multivariable regression to better understand/identify if there is the relationship between maturity and volatility.

Q2: The low R^2 of 0.00097 and the high P-value of .22853351070803132 suggest that the current yield spread is not a good predictor of the next day's change. Further analysis could use a longer period or another variable to see if predictability could be identified.

Q3: The yield curve was inverted for 36.07% of observed days, with nearly all inverted days occurring between July 2022 and August 2024. Further analysis could see why exactly the inversion lasted so long under one period.

Actions that need to be completed:

Download and clean Treasury data. Done

Perform statistical calculations and tests. Done

Generate graphs and analyze results. Done

References/Source files:

https://catalog.data.gov/dataset/interest-rate-statistics-daily-treasury-yield-curve-rates?from_hint=eyJxIjoiIiwic29ydCI6InJlbGV2YW5jZSJ9

https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value=2026

Reflection (sub-task-8)

I enjoyed this project because it allowed me to blend my 2 majors into an enjoyable and interesting project. At first, I was a bit surprised by the weak linear relationship for questions 1 and 2 until I realized that the results made more sense than my hypothesis. I was also surprised by how long the yield curve was inverted over primarily one interval for question 3. Overall, I learned more about treasury data and how python and statistical methods can be used to analyze it and display it. If I were to redo this project, I would use a larger set of data and use the other maturities on the yield curves as well.

In this course, I've become more comfortable using python to solve questions. The assignments best helped me prepare for this project, and I enjoyed the freedom to select a project that I was most interested in.

Reproducing the Results

Download this GitHub repository. Python and the following libraries are required:

pandas
NumPy
SciPy
Matplotlib

And run the scripts Q1.py , Q2.py , and Q3.py
