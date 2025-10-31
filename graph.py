import pandas as pd
import matplotlib.pyplot as plt

# Load the updated IPD CSV file
ipd_df = pd.read_csv("Gangasheel_IPD_Report_2025 (1).csv", header=0, quotechar='"', engine="python")

# Clean column headers
ipd_df.columns = [col.strip() for col in ipd_df.columns]

# Rename DEPARTMENT column to Department for consistency
ipd_df.rename(columns={"DEPARTMENT": "Department"}, inplace=True)

# Define months available in your file (Jan to Sep)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep"]

# Filter relevant columns (Department + months)
bar_df = ipd_df[["Department"] + months].copy()

# Convert monthly values to integers, filling missing with 0
for month in months:
    bar_df[month] = pd.to_numeric(bar_df[month], errors="coerce").fillna(0).astype(int)

# Separate out TOTAL row, if it exists
is_total = bar_df["Department"].str.upper() == "TOTAL"
total_row = bar_df[is_total]
dept_rows = bar_df[~is_total]

# Combine department rows and total row (at the bottom)
bar_df = pd.concat([dept_rows, total_row])

# Set Department as index
bar_df.set_index("Department", inplace=True)

# Transpose so months are rows, departments are columns
transposed_df = bar_df.T

# --- Plotting ---
plt.figure(figsize=(12, 7))
transposed_df.plot(kind="bar", figsize=(12, 7))

plt.title("Monthly IPD Report - Gangasheel Ayurvedic College (Jan–Sep 2025)", fontsize=16)
plt.xlabel("Month", fontsize=12)
plt.ylabel("Number of Patients", fontsize=12)
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.xticks(rotation=0)
plt.legend(title="Department", bbox_to_anchor=(1.02, 1), loc="upper left", fontsize=9)
plt.tight_layout()

# Save and show the plot
plt.savefig("ipd_Monthly_Bar_2025.png", dpi=300)
plt.show()
