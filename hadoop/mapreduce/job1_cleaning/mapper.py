#!/usr/bin/env python3
import sys, csv

reader = csv.DictReader(sys.stdin)
fields = reader.fieldnames

def clean_float(value, default=0.0, min_v=None, max_v=None):
    try:
        x = float(value)
    except Exception:
        x = default
    if min_v is not None:
        x = max(min_v, x)
    if max_v is not None:
        x = min(max_v, x)
    return x

print(",".join(fields))
seen = set()

for row in reader:
    sid = row.get("student_id", "").strip()
    if not sid or sid in seen:
        continue
    seen.add(sid)

    row["attendance"] = str(clean_float(row.get("attendance"), 0, 0, 100))
    row["grade"] = str(clean_float(row.get("grade"), 0, 0, 20))
    row["assignments"] = str(clean_float(row.get("assignments"), 0, 0, 100))
    row["exam_score"] = str(clean_float(row.get("exam_score"), 0, 0, 20))
    row["study_hours"] = str(clean_float(row.get("study_hours"), 0, 0, 40))
    row["internet_usage"] = str(clean_float(row.get("internet_usage"), 0, 0, 12))
    row["participation"] = str(clean_float(row.get("participation"), 0, 0, 100))

    print(",".join(str(row.get(f, "")).replace(",", " ") for f in fields))
