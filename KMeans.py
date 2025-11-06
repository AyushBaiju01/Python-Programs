import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.cm as cm
from sklearn.datasets import load_iris
from sklearn.cluster import KMeans

# Load the Iris dataset
X, y = load_iris(return_X_y=True)

# Apply K-Means clustering (3 clusters for 3 iris species)
kmeans = KMeans(n_clusters=3, random_state=2)
pred = kmeans.fit_predict(X)

# Create the figure
plt.figure(figsize=(12, 5))

# ---------- Plot 1: Sepal features ----------
plt.subplot(1, 2, 1)
plt.scatter(X[:, 0], X[:, 1], c=pred, cmap=cm.Accent)
plt.grid(True)

# Mark cluster centers
for center in kmeans.cluster_centers_:
    plt.scatter(center[0], center[1], marker='^', c='red', s=100, edgecolor='black')

plt.xlabel("Sepal Length (cm)")
plt.ylabel("Sepal Width (cm)")
plt.title("K-Means Clusters (Sepal Features)")

# ---------- Plot 2: Petal features ----------
plt.subplot(1, 2, 2)
plt.scatter(X[:, 2], X[:, 3], c=pred, cmap=cm.Accent)
plt.grid(True)

# Mark cluster centers
for center in kmeans.cluster_centers_:
    plt.scatter(center[2], center[3], marker='^', c='red', s=100, edgecolor='black')

plt.xlabel("Petal Length (cm)")
plt.ylabel("Petal Width (cm)")
plt.title("K-Means Clusters (Petal Features)")

# Display plots
plt.tight_layout()
plt.show()
