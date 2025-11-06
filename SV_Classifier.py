import pandas as pd
import numpy as numpy
import matplotlib.pyplot as plt

from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_digits

data = load_digits()
X = data.data
Y = data.target
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size = 0.3, random_state = 42)

model = SVC(kernel="linear")
model.fit(X_train, Y_train)

Y_predict = model.predict(X_test)
ACC = accuracy_score(Y_test, Y_predict)
CM = confusion_matrix(Y_test, Y_predict)

print(Y_predict)
print(ACC)
print(CM)