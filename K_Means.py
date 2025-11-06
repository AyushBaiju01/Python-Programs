import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.datasets import load_iris

data = load_iris()
X = data.data[:, :2]

model = KMeans(n_clusters = 4, max_iter = 3)
Output = model.fit(X)

centers = Output.cluster_centers_
labels = Output.labels_

plt.scatter(X[:, 0], X[:, 1], c = labels, cmap = "rainbow")
plt.xlabel("Sepal Length")
plt.ylabel("Sepal Width")
plt.show()