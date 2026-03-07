while True:

    name = input("Enter student name (or type Exit): ")

    if name.lower() == "exit":
        break

    m1 = float(input("Enter mark 1: "))
    m2 = float(input("Enter mark 2: "))
    m3 = float(input("Enter mark 3: "))

    average = (m1 + m2 + m3) / 3

    if average >= 75:
        grade = "A"
    elif average >= 60:
        grade = "B"
    elif average >= 40:
        grade = "C"
    else:
        grade = "Fail"

    print("------------------------------")
    print("Name   :", name)
    print("Average:", round(average,2))
    print("Grade  :", grade)
    print("------------------------------")
    