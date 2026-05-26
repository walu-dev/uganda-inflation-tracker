import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
data = pd.read_csv(r"C:\Users\Xavietech\Desktop\BOU Data Aalyst\Uganda_inflation_tracker\inflation_data.csv")

#convert the 'month' column to datetime format
data["month"]= pd.to_datetime(data['month'])

#basic analysis
average_inflation = data['inflation_rate'].mean()
highest_inflation = data.loc[data['inflation_rate'].idxmax()]
lowest_inflation = data.loc[data['inflation_rate'].idxmin()]

#calculate the monthly change
data['monthly_change']= data['inflation_rate'].diff()

print("UGANDA INFLATION TRACKER")
print("------------------------")
print(f"Average inflation: {average_inflation:.2f}%")
print(f"Highest inflation: {highest_inflation['inflation_rate']}% in {highest_inflation['month'].strftime('%B %Y')}")
print(f"Lowest inflation: {lowest_inflation['inflation_rate']}% in {lowest_inflation['month'].strftime('%B %Y')}")

print("\nData with monthly change:")
def classify_inflation(rate):
    if rate < 4:
        return "Low"
    elif rate < 5:
        return "Moderate"
    else:
        return "High"
data["category"] = data["inflation_rate"].apply(classify_inflation)

def inflation_status(monthly_change):
    if monthly_change < 0:
        return "Falling"
    elif monthly_change > 0:
        return "Rising"
    else:
        return "Stable"

data["status"] = data["monthly_change"].apply(inflation_status)

print(data)

#adding a rolling average to smooth out the trend

data["rolling_avg"] = data["inflation_rate"].rolling(3).mean()

#plotting the inflation trend
plt.figure(figsize=(10, 5))

plt.plot(
    data["month"],
    data["inflation_rate"],
    marker="o",
    label="Inflation Rate"
)

plt.plot(
    data["month"],
    data["rolling_avg"],
    marker="s",
    label="3-Month Rolling Average"
)

plt.title("Uganda Inflation Trend - 2025")
plt.xlabel("Month")
plt.ylabel("Inflation Rate (%)")

plt.legend()
plt.grid(True)
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

#exporting the analysis to a new CSV file
data.to_csv("inflation_analysis_output.csv", index=False)
print("\nAnalysis exported successfully.")