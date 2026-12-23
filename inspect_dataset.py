import pandas as pd

# Load the phishing website dataset
file_path = "dataset/PhiUSIIL_Phishing_URL_Dataset.csv"

data = pd.read_csv(file_path)

# Display dataset information
print("\n========== DATASET INFORMATION ==========")

print("\nTotal Rows and Columns:")
print(data.shape)

print("\nColumn Names:")
print(data.columns.tolist())

print("\nFirst 5 Records:")
print(data.head())

print("\nMissing Values:")
print(data.isnull().sum().sum())

print("\nDataset Labels:")
label_column = next(
    (col for col in data.columns if col.lower() == "label"),
    None
)

if label_column:
    print(data[label_column].value_counts())
else:
    print("Label column not found!")

print("\nDataset loaded successfully!")