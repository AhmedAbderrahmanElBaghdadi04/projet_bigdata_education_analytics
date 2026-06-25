#!/usr/bin/env python3
import sys

current_key = None
total = 0.0
count = 0

for line in sys.stdin:
    key, value = line.strip().split("\t")
    grade, c = value.split(",")
    grade = float(grade)
    c = int(c)

    if current_key and key != current_key:
        print(f"{current_key}\taverage_grade={total/count:.2f}\tstudents={count}")
        total, count = 0.0, 0

    current_key = key
    total += grade
    count += c

if current_key:
    print(f"{current_key}\taverage_grade={total/count:.2f}\tstudents={count}")
