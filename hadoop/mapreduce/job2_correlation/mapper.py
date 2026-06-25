#!/usr/bin/env python3
import sys, csv
reader = csv.DictReader(sys.stdin)

for row in reader:
    try:
        attendance = float(row["attendance"])
        grade = float(row["grade"])
        study_hours = float(row["study_hours"])
        participation = float(row["participation"])
    except Exception:
        continue

    attendance_bucket = int(attendance // 10) * 10
    study_bucket = int(study_hours // 5) * 5
    participation_bucket = int(participation // 10) * 10

    print(f"attendance={attendance_bucket}-{attendance_bucket+9}\t{grade},1")
    print(f"study_hours={study_bucket}-{study_bucket+4}\t{grade},1")
    print(f"participation={participation_bucket}-{participation_bucket+9}\t{grade},1")
