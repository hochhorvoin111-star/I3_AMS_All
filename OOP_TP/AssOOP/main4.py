from openpyxl import Workbook

wb = Workbook()
ws = wb.active
ws.title = "Students"

ws.append(["Name", "Age", "Score"])   # header row
ws.append(["Dara", 20, 85])
ws.append(["Sophea", 19, 92])
ws.append(["Vannak", 21, 78])

wb.save("Dona.xlsx")
print("File created!")