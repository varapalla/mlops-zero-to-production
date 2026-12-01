"""Calculate common regression metrics using a tiny illustrative example."""
from math import sqrt
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

actual = [50, 60, 70]       # House prices in lakh rupees
predicted = [45, 55, 68]

mae = mean_absolute_error(actual, predicted)
mse = mean_squared_error(actual, predicted)
rmse = sqrt(mse)
r2 = r2_score(actual, predicted)

print(f"MAE:  {mae:.2f} lakh")
print(f"MSE:  {mse:.2f} lakh-squared")
print(f"RMSE: {rmse:.2f} lakh")
print(f"R²:   {r2:.3f}")
