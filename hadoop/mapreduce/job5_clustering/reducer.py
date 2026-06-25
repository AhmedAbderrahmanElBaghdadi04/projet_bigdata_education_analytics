#!/usr/bin/env python3
import sys
from collections import defaultdict

counts = defaultdict(int)
examples = defaultdict(list)

for line in sys.stdin:
    profile, value = line.strip().split("\t")
    counts[profile] += 1
    if len(examples[profile]) < 5:
        examples[profile].append(value)

for profile in sorted(counts):
    print(f"{profile}\tstudents={counts[profile]}\texamples={' | '.join(examples[profile])}")
