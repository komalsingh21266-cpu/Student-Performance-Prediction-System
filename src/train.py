import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load processed data
X = pd.read_csv("data/processed/student_processed.csv")
y = pd.read_csv("data/raw/student_grades.csv")["Social"].apply(lambda x: 1 if x >= 50 else 0)

# Train model
model = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)
model.fit(X, y)

# Save model
joblib.dump(model, "models/model.pkl")

print("Model trained and saved.")
