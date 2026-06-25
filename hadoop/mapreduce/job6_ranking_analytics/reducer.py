#!/usr/bin/env python3
import sys
from collections import defaultdict

students = []
dept_sum = defaultdict(float)
dept_count = defaultdict(int)
dept_failures = defaultdict(int)

for line in sys.stdin:
    parts = line.strip().split("\t")
    if not parts:
        continue
    if parts[0] == "STUDENT":
        _, grade, sid, dept, result = parts
        students.append((float(grade), sid, dept, result))
    elif parts[0] == "DEPARTMENT":
        _, dept, grade, count, failures = parts
        dept_sum[dept] += float(grade)
        dept_count[dept] += int(count)
        dept_failures[dept] += int(failures)

print("TOP_10_STUDENTS")
for grade, sid, dept, result in sorted(students, reverse=True)[:10]:
    print(f"{sid}\t{dept}\tgrade={grade:.2f}\t{result}")

print("\nWEAKEST_10_STUDENTS")
for grade, sid, dept, result in sorted(students)[:10]:
    print(f"{sid}\t{dept}\tgrade={grade:.2f}\t{result}")

print("\nDEPARTMENT_ANALYTICS")
for dept in sorted(dept_count):
    avg = dept_sum[dept] / dept_count[dept]
    failure_rate = dept_failures[dept] / dept_count[dept] * 100
    print(f"{dept}\taverage_grade={avg:.2f}\tfailure_rate={failure_rate:.2f}%\tstudents={dept_count[dept]}")
