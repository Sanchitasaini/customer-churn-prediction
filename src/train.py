import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load data
df = pd.read_csv("data/cleaned.csv")

# Convert all categorical columns to numeric
df = pd.get_dummies(df, drop_first=True)

# Target column
target_col = [col for col in df.columns if "Churn" in col]

if target_col:
    y = df[target_col[0]]
    X = df.drop(target_col[0], axis=1)
else:
    print("Churn column not found!")
    exit()

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, predictions)

print("Accuracy:", accuracy)

# Save model
joblib.dump(model, "model.pkl")

print("Model saved successfully!")