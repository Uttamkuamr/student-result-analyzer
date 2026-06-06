from analyzer import (
    add_student,
    show_all,
    find_topper,
    calculate_average,
    pass_fail,
    generate_report
)


def show_menu():
    print("\n====== Student Result Analyzer ======")
    print("1. Add Student")
    print("2. Show All Students")
    print("3. Find Topper")
    print("4. Calculate Average")
    print("5. Pass/Fail List")
    print("6. Generate Report")
    print("7. Exit")
    print("=====================================")


def main():
    print("Welcome to Student Result Analyzer!")
    while True:
        show_menu()
        choice = input("Enter choice (1-7): ").strip()

        if choice == "1":
            name = input("Enter student name: ").strip().title()
            try:
                marks = int(input("Enter marks (0-100): "))
                print(add_student(name, marks))
            except ValueError:
                print("Invalid marks! Enter a number.")

        elif choice == "2":
            print(show_all())

        elif choice == "3":
            print(find_topper())

        elif choice == "4":
            print(calculate_average())

        elif choice == "5":
            pass_fail()

        elif choice == "6":
            print(generate_report())

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Enter 1-7.")


if __name__ == "__main__":
    main()