import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load dataset
path = Path(__file__).resolve().parent.parent
df = pd.read_csv(path / "data" / "Student_Performance.csv")

# Data cleaning
df.columns = df.columns.str.strip()
df.rename(columns={
    "Attendence": "Attendance",
    "Staisfaction": "Satisfaction"
}, inplace=True)

df.drop_duplicates(inplace=True)

# Display dataset
print(df.head())

# Statistical analysis
print(df.describe())

# Performance analysis
print("Average Final Marks:", df["Final"].mean())
print("Highest Final Marks:", df["Final"].max())
print("Lowest Final Marks:", df["Final"].min())

# Pass/Fail analysis
print(df["PASS/FAIL"].value_counts())

# Department-wise performance
print(df.groupby("Department")["Final"].mean())

# Visualization
plt.bar(df["Name"], df["Final"], color="skyblue")
plt.xlabel("Student Name")
plt.ylabel("Final Marks")
plt.title("Student Academic Performance")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
