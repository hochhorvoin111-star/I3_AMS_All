import openpyxl

workbook = openpyxl.Workbook()
sheet = workbook.active
sheet.title = "Students"

sheet.append(["ID", "Name", "Age"])      # header row
sheet.append([1, "Sok", 20])
sheet.append([2, "Dara", 21])
sheet.append([3, "Nita", 20])

workbook.save("student_itc.xlsx")