#!/usr/bin/env python3
import sys, csv
reader = csv.DictReader(sys.stdin)

for row in reader:
    try:
        sid = row["student_id"]
        grade = float(row["grade"])
        attendance = float(row["attendance"])
        participation = float(row["participation"])
    except Exception:
        continue

    if grade >= 16 and attendance >= 80 and participation >= 70:
        profile = "Excellent"
    elif grade >= 10 and attendance >= 60:
        profile = "Average"
    elif grade < 8 or attendance < 45:
        profile = "At Risk"
    else:
        profile = "Weak"

    print(f"{profile}\t{sid},grade={grade},attendance={attendance}")
