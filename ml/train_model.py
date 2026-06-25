import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib

ROOT = Path(__file__).resolve().parents[1]
data_path = ROOT / "data" / "raw" / "students_education_analytics_10000.csv"
df = pd.read_csv(data_path)

# Cleaning rapide côté ML
numeric_cols = ["age", "attendance", "grade", "assignments", "exam_score", "study_hours", "internet_usage", "participation"]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df = df.drop_duplicates(subset=["student_id"]).dropna()
df["grade"] = df["grade"].clip(0, 20)
df["attendance"] = df["attendance"].clip(0, 100)

X = df[["age", "gender", "department", "attendance", "grade", "assignments", "exam_score", "study_hours", "internet_usage", "participation"]]
y = df["final_result"].map({"FAILURE": 0, "SUCCESS": 1})

preprocess = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), ["age", "attendance", "grade", "assignments", "exam_score", "study_hours", "internet_usage", "participation"]),
        ("cat", OneHotEncoder(handle_unknown="ignore"), ["gender", "department"]),
    ]
)

model = Pipeline(steps=[
    ("preprocess", preprocess),
    ("classifier", RandomForestClassifier(n_estimators=120, random_state=42))
])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42, stratify=y)
model.fit(X_train, y_train)

pred = model.predict(X_test)
acc = accuracy_score(y_test, pred)

print(f"Accuracy: {acc:.4f}")
print("Confusion Matrix:")
print(confusion_matrix(y_test, pred))
print("Classification Report:")
print(classification_report(y_test, pred))

joblib.dump(model, ROOT / "ml" / "student_success_model.pkl")
print("Modèle sauvegardé : ml/student_success_model.pkl")
