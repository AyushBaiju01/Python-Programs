import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, precision_score, recall_score

data = load_iris()
X = data.data
Y = data.target
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size = 0.3, random_state = 42)

model = GaussianNB()
model.fit(X_train, Y_train)

Y_predict = model.predict(X_test)
ACC = accuracy_score(Y_predict, Y_test)
PRE = precision_score(Y_predict, Y_test, average = "weighted")
REC = recall_score(Y_predict, Y_test, average = "weighted")

print(Y_predict)
print("Accuracy of the model is ", ACC)
print("Precision of the model is ", PRE)
print("Recall Score of the model is ", REC)