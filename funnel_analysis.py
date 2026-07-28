import pandas as pd
import matplotlib.pyplot as plt
# Load the dataset
df = pd.read_csv("funnel_events_sample.csv")

# Convert timestamp column
df["timestamp"] = pd.to_datetime(df["timestamp"])


# Calculate user conversion time

user_time = df.groupby("user_id")["timestamp"].agg(
    first_step="min",
    last_step="max"
)


user_time["conversion_time_minutes"] = (
    user_time["last_step"] -
    user_time["first_step"]
).dt.total_seconds()/60


average_time = user_time["conversion_time_minutes"].mean()


print("\nAverage Time To Convert:")
print(round(average_time,2),"minutes")

# Data Quality Checks

print("\nMissing Values:")
print(df.isnull().sum())


print("\nDuplicate Rows:")
print(df.duplicated().sum())


# Remove duplicate events
df = df.drop_duplicates()

# Display first few rows
print(df.head())

# Display dataset information
print("\nDataset Information:")
df.info()

# Define the funnel order
steps = [
    "visited_site",
    "signup_started",
    "details_filled",
    "email_verified",
    "purchase_completed"
]

# Count unique users at each stage
print("\nUnique Users at Each Stage")

user_counts = []

for step in steps:
    count = df[df["step"] == step]["user_id"].nunique()
    user_counts.append(count)
    print(f"{step}: {count}")

# Calculate conversion rates
print("\nConversion Rates")

conversion_rates = [100]

for i in range(1, len(user_counts)):
    rate = (user_counts[i] / user_counts[i - 1]) * 100
    conversion_rates.append(round(rate, 2))

# Calculate drop-offs
print("\nDrop-offs")

dropoffs = [0]

for i in range(1, len(user_counts)):
    lost = user_counts[i - 1] - user_counts[i]
    dropoffs.append(lost)

# Create summary table
summary = pd.DataFrame({
    "Step": steps,
    "Users": user_counts,
    "Conversion Rate (%)": conversion_rates,
    "Drop-off": dropoffs
})

print("\nFunnel Summary")
print(summary)

plt.figure(figsize=(8,5))

plt.bar(steps, user_counts)

plt.xlabel("Funnel Steps")
plt.ylabel("Number of Users")
plt.title("User Conversion Funnel")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("funnel_analysis_chart.png")

plt.show()


max_drop = max(dropoffs)

index = dropoffs.index(max_drop)


print("\n===== Biggest Drop-off =====")

if index > 0:
    print(f"Between: {steps[index-1]} → {steps[index]}")
    print(f"Users Lost: {max_drop}")
else:
    print("No drop-off detected")

# Save funnel analysis result
summary.to_csv("funnel_summary.csv", index=False)

print("\nFunnel summary saved successfully!")

overall_conversion = (
    user_counts[-1] / user_counts[0]
) * 100


print("\nOverall Conversion Rate:")
print(round(overall_conversion,2), "%")

# Convert timestamp column
df["timestamp"] = pd.to_datetime(df["timestamp"])


# Calculate user conversion time

user_time = df.groupby("user_id")["timestamp"].agg(
    first_step="min",
    last_step="max"
)


user_time["conversion_time_minutes"] = (
    user_time["last_step"] -
    user_time["first_step"]
).dt.total_seconds()/60


average_time = user_time["conversion_time_minutes"].mean()


print("\nAverage Time To Convert:")
print(round(average_time,2),"minutes")