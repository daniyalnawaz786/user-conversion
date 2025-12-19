import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# 1. Create DataFrame
# -------------------------------
data = {
    "User_ID": [101, 102, 103, 104, 105, 106],
    "Country": ["USA", "India", "USA", "UK", None, "India"],
    "Age": [25, None, 30, 22, 29, None],
    "Plan": ["Free", "Pro", "Free", "Pro", "Free", "Pro"],
    "Converted": ["Yes", "No", "Yes", "No", "No", "Yes"],
    "Signup_Date": [
        "2024-01-10", "2024-01-12", "2024-02-01",
        "2024-02-05", "2024-02-20", "2024-03-01"
    ]
}

df = pd.DataFrame(data)

# -------------------------------
# 2. Data Cleaning
# -------------------------------

# Fill missing Age with mean
df["Age"] = df["Age"].fillna(df["Age"].mean()).astype(int)

# Convert Converted column to numeric
df["Converted"] = df["Converted"].map({"Yes": 1, "No": 0})

# Convert Signup_Date to datetime
df["Signup_Date"] = pd.to_datetime(df["Signup_Date"])

# -------------------------------
# 3. Feature Engineering
# -------------------------------

df["Signup_Month"] = df["Signup_Date"].dt.month
df["Signup_Month_Name"] = df["Signup_Date"].dt.month_name()

# -------------------------------
# 4. Analysis
# -------------------------------

# Overall conversion rate
overall_conversion = df["Converted"].mean()

# Conversion by plan
conversion_by_plan = df.groupby("Plan")["Converted"].mean()

# Monthly signups
monthly_signups = df["Signup_Month_Name"].value_counts()

# Conversion rate by month
conversion_by_month = df.groupby("Signup_Month_Name")["Converted"].mean()

# -------------------------------
# 5. Print Insights
# -------------------------------

print("Overall Conversion Rate:")
print(overall_conversion)

print("\nConversion Rate by Plan:")
print(conversion_by_plan)

print("\nMonthly Signups:")
print(monthly_signups)

print("\nConversion Rate by Month:")
print(conversion_by_month)

# -------------------------------
# 6. Visualization
# -------------------------------

# Plot 1: Monthly Signups
plt.figure()
monthly_signups.plot(kind="bar", title="Monthly Signups")
plt.xlabel("Month")
plt.ylabel("Number of Users")
plt.show()

# Plot 2: Conversion Rate by Plan
plt.figure()
conversion_by_plan.plot(kind="bar", title="Conversion Rate by Plan")
plt.xlabel("Plan")
plt.ylabel("Conversion Rate")
plt.show()

# Plot 3: Conversion Rate by Month
plt.figure()
conversion_by_month.plot(kind="bar", title="Conversion Rate by Signup Month")
plt.xlabel("Month")
plt.ylabel("Conversion Rate")
plt.show()
