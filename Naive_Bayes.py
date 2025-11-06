# Naive Bayes Classifier

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris

#Load Dataset
data = load_iris()
X = data.data
Y = data.target
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size = 0.3, random_state = 42)

#Model Training
model = GaussianNB()
model.fit(X_train, Y_train)

#Model Prediction and Performance Evaluation
Y_predict = model.predict(X_test)
ACC = accuracy_score(Y_test, Y_predict)
PRE = precision_score(Y_test, Y_predict, average = "weighted")
REC = recall_score(Y_test, Y_predict, average = "weighted")

#Outputs
print(Y_predict)
print(ACC)
print(PRE)
print(REC)