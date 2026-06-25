#!/usr/bin/env python3
import sys, csv
reader = csv.DictReader(sys.stdin)

for row in reader:
    try:
        sid = row["student_id"]
        grade_norm = float(row["grade"]) / 20 * 100
        attendance = float(row["attendance"])
        study_norm = float(row["study_hours"]) / 40 * 100
        participation = float(row["participation"])
    except Exception:
        continue

    score = (grade_norm * 0.40) + (attendance * 0.25) + (study_norm * 0.20) + (participation * 0.15)
    predicted = "SUCCESS" if score >= 55 else "FAILURE"
    print(f"{sid}\t{score:.2f}\t{predicted}")
