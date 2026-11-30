import openpyxl
from pathlib import Path

# main2.py is in Ass_OOP, the xlsx is one folder up
file_path = Path(__file__).resolve().parent.parent / "students_id.xlsx"

workbook = openpyxl.load_workbook(file_path)
sheet = workbook["Students"]

for row in sheet.iter_rows(values_only=True):
    print(row)
