subjects = ["maths", "physics", "python", "linux", "english"]

for i in range(5):                   
    file = open("data/students.csv")
    file.readline()                  

    total = 0
    count = 0
    highest = 0
    lowest = 100

    for line in file:                
        parts = line.strip().split(",")
        value = parts[i + 2]         
        if value != "":
            mark = int(value)
            total = total + mark
            count = count + 1
            if mark > highest:
                highest = mark
            if mark < lowest:
                lowest = mark

    file.close()
    print(subjects[i], "mean:", round(total / count,2), "highest:", highest, "lowest:", lowest)
