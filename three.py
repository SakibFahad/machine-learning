import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

df = pd.read_csv("employee_salary.csv")

# 3(a): Convert Education_Level into numeric values
edu_map = {"Bachelor's": 1, "Master's": 2, "PhD": 3}
df["Education_Num"] = df["Education_Level"].map(edu_map)

# 3(b): Multiple Linear Regression features and target
X_multi = df[["Experience", "Education_Num", "Technical_Skills"]]
y = df["Monthly_Salary"]

# 3(c): 80% train and 20% test split
X_train, X_test, y_train, y_test = train_test_split(
    X_multi, y, test_size=0.2, random_state=42
)

# 3(d): Train model and predict on test data
mlr = LinearRegression()
mlr.fit(X_train, y_train)
pred_multi = mlr.predict(X_test)

print("Coefficients:", dict(zip(X_multi.columns, mlr.coef_.round(2))))
print("Intercept:", round(mlr.intercept_, 2))
print("\nActual vs Predicted:")
print(pd.DataFrame({"Actual": y_test.values, "Predicted": pred_multi.round(2)}))

# 3(e): Evaluate using MAE, MSE, and R2 score
mae = mean_absolute_error(y_test, pred_multi)
mse = mean_squared_error(y_test, pred_multi)
r2 = r2_score(y_test, pred_multi)

print("\nMAE:", round(mae, 2))
print("MSE:", round(mse, 2))
print("R2 Score:", round(r2, 3))

# 3(f): Compare Simple Linear Regression (Experience only) vs Multiple Linear Regression
slr = LinearRegression()
slr.fit(X_train[["Experience"]], y_train)
pred_slr = slr.predict(X_test[["Experience"]])

print("\nSimple LR -> MAE:", round(mean_absolute_error(y_test, pred_slr), 2),
      "| MSE:", round(mean_squared_error(y_test, pred_slr), 2),
      "| R2:", round(r2_score(y_test, pred_slr), 3))
print("Multiple LR -> MAE:", round(mae, 2),
      "| MSE:", round(mse, 2),
      "| R2:", round(r2, 3))