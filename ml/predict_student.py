import joblib
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
model = joblib.load(ROOT / "ml" / "student_success_model.pkl")

student = pd.DataFrame([{
    "age": 21,
    "gender": "M",
    "department": "IIR",
    "attendance": 82,
    "grade": 14.5,
    "assignments": 78,
    "exam_score": 13.8,
    "study_hours": 15,
    "internet_usage": 4,
    "participation": 75
}])

prediction = model.predict(student)[0]
proba = model.predict_proba(student)[0][1]

print({
    "predicted_result": "SUCCESS" if prediction == 1 else "FAILURE",
    "success_probability": round(float(proba), 4)
})
