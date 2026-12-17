# Experiment 12: Feature selection and train-test split
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

# Load dataset
df = pd.read_csv("Titanic.csv")

# Select input features and target
feature_columns = ["Pclass", "Sex", "Age", "Fare"]
X = df[feature_columns].copy()
y = df["Survived"].copy()

print("--- Selected Input Features ---")
print(X.head())

print("\n--- Target Attribute ---")
print(y.head())

# Basic preprocessing
X["Age"] = X["Age"].fillna(X["Age"].median())
X["Fare"] = X["Fare"].fillna(X["Fare"].median())

encoder = LabelEncoder()
X["Sex"] = encoder.fit_transform(X["Sex"].astype(str))

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

print("\nNumber of training samples:", X_train.shape[0])
print("Number of testing samples :", X_test.shape[0])
print("Number of input features  :", X_train.shape[1])

print("\nTraining feature array shape:", np.array(X_train).shape)
print("Testing feature array shape :", np.array(X_test).shape)