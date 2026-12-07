import csv
import pandas as pd

rows = [
    ["Employee_ID", "Experience", "Education_Level", "Technical_Skills", "Working_Hours", "Monthly_Salary"],
    ["E1", 1, "Bachelor's", 5, 40, 30000],
    ["E2", 2, "Bachelor's", 6, 42, 36000],
    ["E3", 3, "Master's", 7, 40, 45000],
    ["E4", 4, "Master's", 8, 45, 55000],
    ["E5", 5, "PhD", 8, 42, 68000],
    ["E6", 1.5, "Bachelor's", 4, 38, 31000],
    ["E7", 2.5, "Bachelor's", 6, 40, 38000],
    ["E8", 3.5, "Master's", 7, 44, 48000],
    ["E9", 4.5, "Master's", 9, 45, 60000],
    ["E10", 6, "PhD", 9, 45, 75000],
    ["E11", 2, "Bachelor's", 5, 40, 35000],
    ["E12", 3, "Bachelor's", 7, 42, 42000],
    ["E13", 4, "Master's", 6, 40, 47000],
    ["E14", 5, "Master's", 8, 43, 58000],
    ["E15", 7, "PhD", 9, 46, 80000],
    ["E16", 1, "Bachelor's", 3, 36, 28000],
    ["E17", 2, "Master's", 6, 40, 41000],
    ["E18", 4, "Bachelor's", 7, 42, 46000],
    ["E19", 6, "Master's", 8, 44, 63000],
    ["E20", 8, "PhD", 10, 48, 90000],
]

# 1(a) & 1(b): csv module and pandas (20 rows)
with open("employee_salary_csv.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)

df = pd.DataFrame(rows[1:], columns=rows[0])
df.to_csv("employee_salary.csv", index=False)

# 1(c): Read and inspect
data = pd.read_csv("employee_salary.csv")
print("Shape:", data.shape)
print(data.info())
print(data.describe())

# 1(d): Min/Max salary and average experience
print("Min Salary:", data["Monthly_Salary"].min())
print("Max Salary:", data["Monthly_Salary"].max())
print("Average Experience:", data["Experience"].mean())