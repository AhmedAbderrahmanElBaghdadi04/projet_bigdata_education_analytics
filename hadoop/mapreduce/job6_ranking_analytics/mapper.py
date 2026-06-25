#!/usr/bin/env python3
import sys, csv
reader = csv.DictReader(sys.stdin)

for row in reader:
    try:
        sid = row["student_id"]
        dept = row["department"]
        grade = float(row["grade"])
        final_result = row["final_result"]
    except Exception:
        continue

    print(f"STUDENT\t{grade}\t{sid}\t{dept}\t{final_result}")
    print(f"DEPARTMENT\t{dept}\t{grade}\t1\t{1 if final_result == 'FAILURE' else 0}")
