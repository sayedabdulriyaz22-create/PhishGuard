import pandas as pd
import joblib

from feature_extraction import extract_features

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, classification_report

print("===== PHISHING MODEL TRAINING =====")

# Load dataset
data = pd.read_csv(
    "dataset/PhiUSIIL_Phishing_URL_Dataset.csv",
    low_memory=False
)

data = data.dropna(subset=["URL", "label"])

print("Dataset loaded:", len(data))

# Extract features using the SAME function as the website
print("Extracting URL features...")

X = pd.DataFrame(
    data["URL"].apply(extract_features).tolist()
)

y = data["label"].astype(int)

print("Features extracted:", X.shape[1])

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create model
model = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        n_jobs=-1
    ))
])

# Train
print("Training model...")
model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)

print("\nAccuracy:", accuracy_score(y_test, predictions))

print("\nClassification Report:")
print(classification_report(y_test, predictions))

# Save model and feature names
joblib.dump(model, "model/phishing_model.pkl")
joblib.dump(X.columns.tolist(), "model/feature_names.pkl")

print("\nNew model saved successfully!")
print("===== TRAINING COMPLETED =====")