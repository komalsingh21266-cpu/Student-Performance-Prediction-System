import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
import joblib
import os

# Load dataset
df = pd.read_csv("data/raw/student_grades.csv")

# Target column
df["passed"] = df["Social"].apply(lambda x: 1 if x >= 50 else 0)
df = df.drop(columns=["Social", "Serial No"])

# Features & target
X = df.drop(columns=["passed"])
y = df["passed"]

# Identify categorical and numerical columns
categorical_cols = ["School Name", "Class", "Years", "Religion"]
numeric_cols = [col for col in X.columns if col not in categorical_cols]

# Preprocessing pipeline
preprocessor = ColumnTransformer([
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols),
    ("num", "passthrough", numeric_cols)
])

# Save preprocessor
os.makedirs("models", exist_ok=True)
joblib.dump(preprocessor, "models/preprocessor.pkl")

# Transform features
X_processed = preprocessor.fit_transform(X)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X_processed, y, test_size=0.2, random_state=42
)

# Save processed dataset
os.makedirs("data/processed", exist_ok=True)
pd.DataFrame(X_processed.toarray() if hasattr(X_processed, "toarray") else X_processed)\
    .to_csv("data/processed/student_processed.csv", index=False)

print("Preprocessing completed and saved.")
