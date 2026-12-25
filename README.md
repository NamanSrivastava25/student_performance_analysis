# Student Performance Report Generator

Automated workflow using **Excel** and **Python (Pandas, OpenPyXL, Matplotlib)** to clean student marks, calculate totals, percentages, grades, and export a summary report with charts.

## Project Files
- `student_marks.xlsx` — Input workbook with `Marks_Report` and `Summary_Dashboard`
- `make_report.py` — Cleans data, computes totals/percentages/status/grades, and exports outputs
- `final_report.xlsx` — Sorted final report
- `subject_avg.png` — Subject-wise class average bar chart

## How to Run
```bash
pip install pandas openpyxl matplotlib
python make_report.py

## Sample Output
- **Topper:** Ananya Mishra (91.7%)
- **Pass/Fail:** 7 Pass / 1 Fail

![Subject Average Chart](subject_avg.png)

