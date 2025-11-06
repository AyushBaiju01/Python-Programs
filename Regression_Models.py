#Linear Regression

import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

#CSV Creation
data = {"X":list(range(1, 11)), "Y":[2 * x for x in range(1, 11)]}
df = pd.DataFrame(data)
df.to_csv("training_data.csv", index = False)
print("Training_data.csv created successfully!!")

#Data Reading and filtering
data = pd.read_csv("training_data.csv")

X = data["X"].values.reshape(-1, 1)
Y = data["Y"].values

#Model Training
model = LinearRegression()
model.fit(X, Y)

#Model Prediction and Performance
Y_predict = model.predict(X)
MSE = mean_squared_error(Y, Y_predict)
R2 = r2_score(Y, Y_predict)

#Outputs
print(Y_predict)
print(MSE)
print(R2)

#Graph Creation
plt.scatter(X, Y, label = "Data")
plt.plot(X, Y_predict, color = "red", label = "Regression Line")
plt.title("Simple Linear Regression")
plt.xlabel("X")
plt.xlabel("Y")
plt.legend()
plt.show()


#Multi-Variable Regression

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

#CSV Creation
data = {"X":list(range(1, 11)), "Y":[2 * x for x in range(1, 11)]}
df = pd.DataFrame(data)
df.to_csv("training_data.csv", index = False)
print("training_data.csv created successfully!!")

#Data Reading and Filtering
data = pd.read_csv("training_data.csv")
X = data.drop("Y", axis = 1)
Y = data["Y"]

#Model Training
model = LinearRegression()
model.fit(X, Y)

#Model Prediction and Performance
Y_predict = model.predict(X)
MSE = mean_squared_error(Y, Y_predict)
R2 = r2_score(Y, Y_predict)

#Outputs
print(Y_predict)
print(MSE)
print(R2)


#Polynomial Regression

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import mean_squared_error, r2_score

#CSV Creation
data = {"X":list(range(1, 11)), "Y":[2 * x for x in range(1, 11)]}
df = pd.DataFrame(data)
df.to_csv("training_data.csv", index = False)
print("training_data.csv created successfully!!!")

#Data Reading and Filtering
data = pd.read_csv("training_data.csv")

X = data["X"].values.reshape(-1, 1)
Y = data["Y"].values
poly = PolynomialFeatures(degree=2)

#Model Training
X_poly = poly.fit_transform(X)
model = LinearRegression()
model.fit(X_poly, Y)

#Model Prediction and Performance
Y_predict = model.predict(X_poly)
MSE = mean_squared_error(Y, Y_predict)
R2 = r2_score(Y, Y_predict)

#Outputs
print(Y_predict)
print(MSE)
print(R2)

#Graph Creation
X_sort, Y_sort = zip(*sorted(zip(X, Y_predict)))
plt.scatter(X, Y, label = "Data")
plt.plot(X_sort, Y_sort, color = "red", label = "Polynomial Regression")
plt.title("Polynomial Regression")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.show()