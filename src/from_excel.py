import openpyxl

book = openpyxl.load_workbook("data/students.xlsx")
sheet = book.active

for row in sheet.iter_rows(min_row=2, values_only=True):
    name = row[1]
    total = 0
    count = 0
    failed = False

    for mark in row[2:]:
        if mark is not None:       # blank cell
            total = total + int(mark)
            count = count + 1
            if int(mark) < 40:
                failed = True

    percentage = round(total / count, 2)

    if failed:
        result = "Fail"
    elif count < 5:
        result = "Incomplete"
    else:
        result = "Pass"

    print(name, total, percentage, result)
