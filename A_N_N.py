import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix
from sklearn.metrics import ConfusionMatrixDisplay

data = load_iris()
X = data.data
Y = data.target
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size = 0.3, random_state = 42)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

model = MLPClassifier(hidden_layer_sizes = (10, 5), activation = "relu", max_iter = 1000, random_state = 42)
model.fit(X_train, Y_train)

Y_predict = model.predict(X_test)
ACC = accuracy_score(Y_test, Y_predict)
CM = confusion_matrix(Y_test, Y_predict)
CR = classification_report(Y_test, Y_predict)

print(Y_predict)
print(ACC)
print(CM)
print(CR)

CMD = ConfusionMatrixDisplay(confusion_matrix = CM, display_labels = data.target_names)
CMD.plot(cmap = "Blues")
plt.title("Confusion Matrix for ANN")
plt.show()