import openpyxl
excelFilePath = "/Users/angel/Documents/PythonDemo.xlsx"
book = openpyxl.load_workbook(excelFilePath)
sheet = book.active
cell = sheet.cell(row=1, column=2)
print(cell.value)
cell2 = sheet.cell(row=2, column=2).value="Angel"
print(cell2)

print(sheet.max_row)
print(sheet.max_column)
Dict={}
print("*********************************")
# sheet.cell(row=4, column=2).value="A"
# sheet.cell(row=4, column=3).value="B"
# sheet.cell(row=4, column=4).value="C"
for i in range(1, sheet.max_row+1):

    if sheet.cell(row=i, column=1 ).value=="T3":
        for j in range(2,sheet.max_column+1):
            print(sheet.cell(row=i, column=j).value)

            Dict[str(sheet.cell(row=1, column=j).value)] = sheet.cell(row=i, column=j).value
        break



book.save(excelFilePath)

print(Dict)