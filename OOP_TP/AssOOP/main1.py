"""import openpyxl

# Create a new workbook
workbook = openpyxl.Workbook()

# Select the active worksheet
sheet = workbook.active

# Rename the worksheet
sheet.title = "Students"

# Save the Excel file
workbook.save("students.xlsx")"""

import openpyxl

workbook = openpyxl.Workbook()
sheet = workbook.active

sheet.title = "Students"

# Add column headings
sheet["A1"] = "Name"
sheet["B1"] = "Score"

# Add student information
sheet["A2"] = "Dara"
sheet["B2"] = 85

sheet["A3"] = "Sopheak"
sheet["B3"] = 90

# Save
workbook.save("students.xlsx")