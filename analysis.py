import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("worldometer_coronavirus_daily_data.csv")

# Convert date column
df['date'] = pd.to_datetime(df['date'], dayfirst=True)

# Fill missing values
df = df.fillna(0)

# Convert numeric columns
cols = [
    'cumulative_total_cases',
    'daily_new_cases',
    'active_cases',
    'cumulative_total_deaths',
    'daily_new_deaths'
]

for col in cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# -------------------------------
# 1. Global Daily Cases
# -------------------------------
daily_cases = df.groupby('date')['daily_new_cases'].sum()

plt.figure()
daily_cases.plot(figsize=(10,5))
plt.title("Global Daily COVID Cases")
plt.xlabel("Date")
plt.ylabel("Cases")
plt.savefig("daily_cases.png")
plt.show()

# -------------------------------
# 2. Top 5 Countries
# -------------------------------
country_cases = df.groupby('country')['cumulative_total_cases'].max()
top5 = country_cases.sort_values(ascending=False).head(5)

plt.figure()
top5.plot(kind='bar')
plt.title("Top 5 Countries by Total Cases")
plt.ylabel("Cases")
plt.savefig("top_countries.png")
plt.show()

# -------------------------------
# 3. Global Daily Deaths
# -------------------------------
daily_deaths = df.groupby('date')['daily_new_deaths'].sum()

plt.figure()
daily_deaths.plot()
plt.title("Global Daily Deaths")
plt.xlabel("Date")
plt.ylabel("Deaths")
plt.savefig("daily_deaths.png")
plt.show()

# -------------------------------
# 4. Growth Rate
# -------------------------------
growth_rate = daily_cases.pct_change()

plt.figure()
growth_rate.plot()
plt.title("COVID Growth Rate")
plt.xlabel("Date")
plt.ylabel("Growth Rate")
plt.savefig("growth_rate.png")
plt.show()

print("✅ Analysis Completed! Graphs saved successfully.")