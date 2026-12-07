import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

df = pd.read_csv("employee_salary.csv")

# 2(a): Independent (X) and Dependent (y) variables
X = df[["Experience"]]
y = df["Monthly_Salary"]
print("Independent variable: Experience | Dependent variable: Monthly_Salary")

# 2(b): Correlation between Experience and Monthly_Salary
corr = df["Experience"].corr(df["Monthly_Salary"])
print("Correlation:", round(corr, 3))

# 2(c): Scatter plot
plt.scatter(df["Experience"], df["Monthly_Salary"])
plt.xlabel("Experience")
plt.ylabel("Monthly_Salary")
plt.title("Experience vs Monthly Salary")
plt.savefig("problem_2_scatter.png")
plt.close()

# 2(d) & 2(e): Simple Linear Regression, equation, slope & intercept
model = LinearRegression()
model.fit(X, y)

b0 = model.intercept_
b1 = model.coef_[0]
print(f"Equation: Salary = {b0:.2f} + {b1:.2f} * Experience")
print("Intercept:", round(b0, 2))
print("Slope:", round(b1, 2))

# 2(f): Predict Monthly_Salary for 5 years of experience
pred_5 = model.predict(pd.DataFrame({"Experience": [5]}))[0]
print("Predicted Salary (5 years):", round(pred_5, 2))