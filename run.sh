#!/bin/bash
python3 src/from_csv.py > output/report.txt
python3 src/stats.py >> output/report.txt
cat output/report.txt
