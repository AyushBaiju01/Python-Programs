import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt
data = pd.read_csv('training_data.csv')
X = data['X'].values.reshape(-1, 1)
Y = data['Y'].values
model = LinearRegression()
model.fit(X, Y)
Y_pred = model.predict(X)
mse = mean_squared_error(Y, Y_pred)
r2 = r2_score(Y, Y_pred)
plt.scatter(X, Y, label='Data')
plt.plot(X, Y_pred, color='red', label='Regression Line')
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Single Linear Regression')
plt.legend()
plt.show()
print(f"Mean Squared Error: {mse}")
print(f"R-squared (Accuracy): {r2}")