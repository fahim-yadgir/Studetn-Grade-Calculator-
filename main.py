def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "Fail"


def add_student():
    name = input("Enter student name: ")
    subjects = int(input("Enter number of subjects: "))

    marks = []

    for i in range(subjects):
        m = float(input(f"Enter marks for subject {i+1}: "))
        marks.append(m)

    total = sum(marks)
    avg = total / subjects
    grade = calculate_grade(avg)

    print("\n----- Result -----")
    print("Name:", name)
    print("Total:", total)
    print("Average:", round(avg, 2))
    print("Grade:", grade)

    with open("results.txt", "a") as f:
        f.write(f"{name}, {total}, {avg:.2f}, {grade}\n")


def main():
    while True:
        print("\n==== Student Grade Calculator ====")
        print("1. Add Student")
        print("2. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")


main()