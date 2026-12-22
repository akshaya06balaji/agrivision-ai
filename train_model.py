from pathlib import Path
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

csv_path = next(Path("dataset").rglob("Crop_recommendation.csv"))
df = pd.read_csv(csv_path)
print("Rows:", len(df))

X = df[["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]]
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

acc = accuracy_score(y_test, model.predict(X_test))
print(f"Accuracy: {acc * 100:.2f}%")

joblib.dump(model, "models/crop_model.pkl")
print("Model saved to models/crop_model.pkl")
