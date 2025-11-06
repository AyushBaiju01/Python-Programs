# Import necessary libraries
import numpy as np
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Step 1: Load the dataset
iris = load_iris()
X = iris.data          # features: sepal & petal measurements
y = iris.target        # labels: 0, 1, 2 (species)

# Step 2: Split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Step 3: Normalize the data (important for ANN)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Step 4: Build the Artificial Neural Network
model = MLPClassifier(hidden_layer_sizes=(10, 5),   # two hidden layers (10 and 5 neurons)
                      activation='relu',            # activation function
                      solver='adam',                # optimization using backpropagation
                      max_iter=1000,                # number of training iterations
                      random_state=42)

# Step 5: Train the network (Backpropagation happens here)
model.fit(X_train, y_train)

# Step 6: Test the model
y_pred = model.predict(X_test)

# Step 7: Evaluate performance
acc = accuracy_score(y_test, y_pred)
conf_mat = confusion_matrix(y_test, y_pred)

print(" Accuracy of ANN model:", acc * 100, "%")
print("\n Confusion Matrix:\n", conf_mat)
print("\n Classification Report:\n", classification_report(y_test, y_pred))

