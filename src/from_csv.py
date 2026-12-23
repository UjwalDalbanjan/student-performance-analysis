file = open("data/students.csv")
file.readline()                  # skip the heading row

for line in file:                # one student per line
    parts = line.strip().split(",")
    name = parts[1]
    total = 0
    count = 0
    failed = False

    for value in parts[2:]:      # the five marks
        if value != "":
            mark = int(value)    # text to number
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

    print(name, total, percentage, result)

file.close()
