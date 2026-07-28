import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv("sleep.csv")

# Remove missing values
df["Sleep Disorder"] = df["Sleep Disorder"].fillna("None")

# Convert text columns into numbers
label_encoders = {}

for column in df.select_dtypes(include=['object']).columns:
    le = LabelEncoder()
    df[column] = le.fit_transform(df[column])
    label_encoders[column] = le

# Target column
target = "Quality of Sleep"

X = df.drop(["Person ID", target], axis=1)
y = df[target]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# Train model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Test accuracy
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print("Model Accuracy:", accuracy)

# Save model
joblib.dump(model, "model/sleep_model.pkl")
joblib.dump(label_encoders, "model/label_encoder.pkl")

print("✅ Model saved successfully!")