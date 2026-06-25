from flask import Flask, jsonify, request
from flask_cors import CORS
import pandas as pd
from pathlib import Path
import joblib

app = Flask(__name__)
CORS(app)

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "raw" / "students_education_analytics_10000.csv"
MODEL_PATH = ROOT / "ml" / "student_success_model.pkl"

def load_data():
    df = pd.read_csv(DATA_PATH)
    numeric_cols = ["attendance", "grade", "assignments", "exam_score", "study_hours", "internet_usage", "participation"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df.dropna()

@app.route("/api/health")
def health():
    return jsonify({"status": "OK", "project": "Education & Learning Analytics"})

@app.route("/api/dashboard")
def dashboard():
    df = load_data()
    total = len(df)
    success = int((df["final_result"] == "SUCCESS").sum())
    failure = int((df["final_result"] == "FAILURE").sum())
    high_risk = int((df["dropout_risk"] == "HIGH").sum())

    return jsonify({
        "total_students": total,
        "success_rate": round(success / total * 100, 2),
        "failure_rate": round(failure / total * 100, 2),
        "dropout_alerts": high_risk,
        "average_grade": round(df["grade"].mean(), 2),
        "average_attendance": round(df["attendance"].mean(), 2)
    })

@app.route("/api/departments")
def departments():
    df = load_data()
    result = (
        df.groupby("department")
        .agg(students=("student_id", "count"),
             average_grade=("grade", "mean"),
             average_attendance=("attendance", "mean"))
        .reset_index()
    )
    result["average_grade"] = result["average_grade"].round(2)
    result["average_attendance"] = result["average_attendance"].round(2)
    return jsonify(result.to_dict(orient="records"))

@app.route("/api/risk")
def risk():
    df = load_data()
    result = df[df["dropout_risk"] == "HIGH"][[
        "student_id", "name", "department", "attendance", "grade", "dropout_risk"
    ]].head(100)
    return jsonify(result.to_dict(orient="records"))

@app.route("/api/correlation")
def correlation():
    df = load_data()
    return jsonify({
        "grade_attendance": round(df["grade"].corr(df["attendance"]), 3),
        "grade_study_hours": round(df["grade"].corr(df["study_hours"]), 3),
        "grade_participation": round(df["grade"].corr(df["participation"]), 3)
    })

@app.route("/api/predict", methods=["POST"])
def predict():
    payload = request.json
    try:
        model = joblib.load(MODEL_PATH)
    except Exception:
        return jsonify({"error": "Modèle ML introuvable. Lancez d'abord : python ml/train_model.py"}), 400

    df = pd.DataFrame([payload])
    pred = model.predict(df)[0]
    proba = model.predict_proba(df)[0][1]
    return jsonify({
        "predicted_result": "SUCCESS" if int(pred) == 1 else "FAILURE",
        "success_probability": round(float(proba), 4)
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)
