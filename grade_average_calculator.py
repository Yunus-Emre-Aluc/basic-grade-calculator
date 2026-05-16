midterm = float(input("Enter midterm grade: "))
final = float(input("Enter final grade: "))

if final < 35:
    print("Final is below 35. You failed directly.")
else:
    average = (midterm * 0.4) + (final * 0.6)

    if average < 35:
        print("Average below 35. FF - Failed")
    elif average < 45:
        print("DC - Passed")
    elif average < 55:
        print("CC - Passed")
    elif average < 70:
        print("CB - Passed")
    elif average < 85:
        print("BB - Passed")
    else:
        print("AA - Passed")

    print("Average:", average)