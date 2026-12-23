# =====================================
# DATA PREPROCESSING AND SPLITTING
# =====================================

import os
import pandas as pd
from sklearn.model_selection import train_test_split

print("\n===== DATA PREPROCESSING =====")

# Remove records without target labels
data = data.dropna(subset=["label"])

# Remove duplicate records
data = data.drop_duplicates()

# Separate target label
y = data["label"]

# Select numerical input features
X = data.drop("label", axis=1)
X = X.select_dtypes(include=["number", "bool"])

# Handle missing and infinite values
X = X.replace([float("inf"), float("-inf")], float("nan"))
X = X.fillna(0)

# Check dataset
print("\nTotal records:", len(data))
print("Total input features:", X.shape[1])
print("Label distribution:")
print(y.value_counts())

# Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create model directory
os.makedirs("model", exist_ok=True)

# Save training and testing datasets
X_train.to_csv("model/X_train.csv", index=False)
X_test.to_csv("model/X_test.csv", index=False)

y_train.to_csv("model/y_train.csv", index=False)
y_test.to_csv("model/y_test.csv", index=False)

# Display results
print("\n===== DATA PREPROCESSING COMPLETED =====")

print("Training records:", X_train.shape[0])
print("Testing records:", X_test.shape[0])
print("Total features:", X_train.shape[1])

print("\nTraining and testing datasets saved successfully!")