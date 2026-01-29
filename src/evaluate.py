import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Load processed data
X = pd.read_csv("data/processed/student_processed.csv")
y = pd.read_csv("data/raw/student_grades.csv")["Social"].apply(lambda x: 1 if x >= 50 else 0)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Load model
model = joblib.load("models/model.pkl")

# Predict
y_pred = model.predict(X_test)

# Evaluation
print("Model Evaluation Metrics")
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
