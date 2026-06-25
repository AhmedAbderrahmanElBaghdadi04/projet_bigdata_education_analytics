#!/usr/bin/env python3
# Reducer d'identité : les données ont été nettoyées dans le mapper.
import sys
for line in sys.stdin:
    print(line.strip())
