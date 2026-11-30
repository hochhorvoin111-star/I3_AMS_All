from openpyxl import load_workbook

wb = load_workbook("students.xlsx")
ws = wb["Students"]

print(ws["B1"].value)
ws["B1"] = 95
wb.save("students.xlsx")
