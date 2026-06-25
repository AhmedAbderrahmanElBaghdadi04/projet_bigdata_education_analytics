#!/usr/bin/env python3
import sys, csv
reader = csv.DictReader(sys.stdin)

for row in reader:
    try:
        sid = row["student_id"]
        attendance = float(row["attendance"])
        avg_grade = (float(row["grade"]) + float(row["exam_score"])) / 2
    except Exception:
        continue

    if attendance < 40 and avg_grade < 8:
        risk = "HIGH"
    elif attendance < 60 or avg_grade < 10:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    print(f"{sid}\tattendance={attendance:.1f}\taverage_grade={avg_grade:.2f}\tdropout_risk={risk}")
