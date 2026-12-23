#!/bin/bash
source venv/bin/activate
echo "Results from CSV" > output/report.txt
python3 src/from_csv.py >> output/report.txt
echo "Results from Excel" >> output/report.txt
python3 src/from_excel.py >> output/report.txt
echo "Subject statistics" >> output/report.txt
python3 src/stats.py >> output/report.txt
cat output/report.txt
