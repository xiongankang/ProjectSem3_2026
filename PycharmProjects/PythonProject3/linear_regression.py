# linear_regression.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

df = pd.read_csv("preprocessed.csv")
X = np.arange(len(df)).reshape(-1, 1)
y = df["humidity_denoised"].values

lr = LinearRegression()
lr.fit(X, y)
y_pred = lr.predict(X)
mse = mean_squared_error(y, y_pred)

print(f"Linear Regression Coefficient: {lr.coef_[0]:.4f}")
print(f"Intercept: {lr.intercept_:.4f}")
print(f"MSE: {mse:.4f}")

plt.figure(figsize=(10, 5))
plt.plot(X, y, label="True Denoised Data", alpha=0.6)
plt.plot(X, y_pred, label="Linear Regression Fit", color="orange", linewidth=2)
plt.xlabel("Sample Index")
plt.ylabel("Soil Humidity (%)")
plt.title("Linear Regression Trend Prediction")
plt.legend()
plt.tight_layout()
plt.savefig("linear_result.png", dpi=300)
plt.close()
print("✅ linear_result.png saved")
