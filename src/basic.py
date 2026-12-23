names = ["Asha", "Ravi", "Meena", "Kiran", "John", "Sara"]
marks = [
    [78, 65, 88, 91, 72],
    [45, 38, 56, 60, 50],
    [92, 89, 95, 94, 85],
    [33, 41, -1, 48, 39],   
    [67, 72, 70, 75, 68],
    [81, 77, 84, 79, 88]
]

for s in range(6):               
    total = 0
    count = 0
    failed = False

    for mark in marks[s]:        
        if mark != -1:
            total = total + mark
            count = count + 1
            if mark < 40:
                failed = True

    percentage = total / count

    if failed:
        result = "Fail"
    elif count < 5:
        result = "Incomplete"
    else:
        result = "Pass"

    print(names[s], total, percentage, result)
