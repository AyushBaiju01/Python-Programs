import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sklearn
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import classification_report, confusion_matrix, ConfusionMatrixDisplay

# Column names for the dataset
colnames = ['Buying_price', 'maint_cost', 'doors',
            'persons', 'lug_boot', 'safety', 'decision']

# Load dataset
data = pd.read_csv('car_evaluation.csv', names=colnames, header=None)

# Plot class distribution
plt.figure(figsize=(5, 5))
sns.countplot(x='decision', data=data)
plt.title('Count plot for decision')
plt.show()

# Replace 'vgood' and 'good' with 'acc' (grouping categories)
data.decision.replace('vgood', 'acc', inplace=True)
data.decision.replace('good', 'acc', inplace=True)

# Check class counts
print("Class distribution after replacement:\n", data['decision'].value_counts())

# Label encoding
new_data = data.apply(LabelEncoder().fit_transform)

# Split features and target
X = new_data.drop(['decision'], axis=1)
y = new_data['decision']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Decision Tree Classifier
dt = DecisionTreeClassifier(criterion="entropy")
dt.fit(X_train, y_train)

# Predictions
dt_pred = dt.predict(X_test)

# Confusion matrix
cm = confusion_matrix(y_test, dt_pred)
cm_display = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=dt.classes_)
cm_display.plot(cmap="Blues")
plt.title("Decision Tree Confusion Matrix")
plt.show()

# Classification report
print("\nClassification Report:\n")
print(classification_report(y_test, dt_pred))
