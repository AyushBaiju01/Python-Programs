# Salary Prediction & Classification Project
# Author: Ayush Baiju
# Date: June 2025

# ==========================
# 1. IMPORT LIBRARIES
# ==========================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier

from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.metrics import classification_report, confusion_matrix

# ==========================
# 2. LOAD DATASET
# ==========================
df = pd.read_csv(r"C:\Users\ayush\Downloads\Datasets\Salary Data.csv")

# ==========================
# 3. CLEANING & PREPROCESSING
# ==========================
df_clean = df.dropna()  # Drop missing values for simplicity

# Create classification target: Salary Level

def label_salary(salary):
    if salary < 70000:
        return "Low"
    elif salary <= 120000:
        return "Medium"
    else:
        return "High"

df_clean["Salary Level"] = df_clean["Salary"].apply(label_salary)

# ==========================
# 4. FEATURE ENGINEERING
# ==========================
features = ["Age", "Gender", "Education Level", "Job Title", "Years of Experience"]
numerical_features = ["Age", "Years of Experience"]
categorical_features = ["Gender", "Education Level", "Job Title"]

# Column transformer for preprocessing
numeric_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="mean")),
    ("scaler", StandardScaler())
])

categorical_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer([
    ("num", numeric_transformer, numerical_features),
    ("cat", categorical_transformer, categorical_features)
])

# ==========================
# 5. REGRESSION MODELS
# ==========================
X_reg = df_clean[features]
y_reg = df_clean["Salary"]

X_train_r, X_test_r, y_train_r, y_test_r = train_test_split(X_reg, y_reg, test_size=0.2, random_state=42)

regression_models = {
    "Linear Regression": LinearRegression(),
    "Random Forest Regressor": RandomForestRegressor(n_estimators=100, random_state=42)
}

reg_results = {}

print("\n===== REGRESSION RESULTS =====")
for name, model in regression_models.items():
    pipe = Pipeline([
        ("preprocessor", preprocessor),
        ("model", model)
    ])
    pipe.fit(X_train_r, y_train_r)
    y_pred = pipe.predict(X_test_r)

    mae = mean_absolute_error(y_test_r, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test_r, y_pred))
    r2 = r2_score(y_test_r, y_pred)

    reg_results[name] = {"MAE": mae, "RMSE": rmse, "R2": r2}

    print(f"\nModel: {name}")
    print("MAE:", mae)
    print("RMSE:", rmse)
    print("R2 Score:", r2)

    # Visualization: Actual vs Predicted
    plt.figure(figsize=(6, 4))
    plt.scatter(y_test_r, y_pred, alpha=0.7, color='navy')
    plt.plot([y_test_r.min(), y_test_r.max()], [y_test_r.min(), y_test_r.max()], 'r--')
    plt.title(f"{name} - Actual vs Predicted Salary")
    plt.xlabel("Actual Salary")
    plt.ylabel("Predicted Salary")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# Comparison Plot - Regression
reg_df = pd.DataFrame(reg_results).T
reg_df.plot(kind='bar', figsize=(10, 5), title='Regression Model Comparison')
plt.ylabel('Error / Score')
plt.grid(True)
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# ==========================
# 6. CLASSIFICATION MODELS
# ==========================
X_class = df_clean[features]
y_class = df_clean["Salary Level"]

X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(X_class, y_class, test_size=0.2, random_state=42)

classification_models = {
    "Decision Tree Classifier": DecisionTreeClassifier(random_state=42),
    "Random Forest Classifier": RandomForestClassifier(n_estimators=100, random_state=42)
}

class_results = {}

print("\n===== CLASSIFICATION RESULTS =====")
for name, model in classification_models.items():
    pipe = Pipeline([
        ("preprocessor", preprocessor),
        ("model", model)
    ])
    pipe.fit(X_train_c, y_train_c)
    y_pred_c = pipe.predict(X_test_c)

    acc = pipe.score(X_test_c, y_test_c)
    report = classification_report(y_test_c, y_pred_c, output_dict=True)
    cm = confusion_matrix(y_test_c, y_pred_c)

    class_results[name] = {"Accuracy": acc}

    print(f"\nModel: {name}")
    print("Accuracy:", acc)
    print("Confusion Matrix:\n", cm)
    print("Classification Report:\n", classification_report(y_test_c, y_pred_c))

    # Visualization: Confusion Matrix Heatmap
    plt.figure(figsize=(5, 4))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=pipe.classes_, yticklabels=pipe.classes_)
    plt.title(f"{name} - Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.tight_layout()
    plt.show()

# Comparison Plot - Classification
class_df = pd.DataFrame(class_results).T
class_df.plot(kind='bar', figsize=(6, 4), legend=False, title='Classification Model Accuracy')
plt.ylabel('Accuracy')
plt.ylim(0.8, 1.0)
plt.grid(True)
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# ==========================
# 7. COMBINED MODEL COMPARISON
# ==========================
combined_df = pd.concat([
    reg_df[["R2"]].rename(columns={"R2": "Score"}),
    class_df.rename(columns={"Accuracy": "Score"})
])

plt.figure(figsize=(8, 5))
sns.barplot(x=combined_df.index, y="Score", data=combined_df, palette="viridis")
plt.title("Combined Model Comparison (Regression R² and Classification Accuracy)")
plt.ylabel("Score")
plt.ylim(0, 1.1)
plt.grid(True)
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()