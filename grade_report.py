def stored_students():
    stored_students = {
        "shane": {
            "maths":78,
            "english":91,
            "science":61,
        },
        "sthe": {
            "maths":91,
            "english":78,
            "science":61,
        },
        "jake" : {
            "maths":70,
            "english":51,
            "science":61,
        },
        "lerato": {
            "maths":97,
            "english":98,
            "science":99,
        },
        "paul": {
            "maths":91,
            "english":98,
            "science":99,
        }
    }
    student_grade_book = {}
    highest_marks = []
    lowest_marks = []
    class_averages = []
    for student, subjects in stored_students.items():
        #for mark in stored_students[student]:
        marks = list(stored_students[student].values())
        average = sum(marks) / len(marks)
        highest = max(marks)
        lowest = min(marks)
        status = "PASS" if average >= 50 else "FAIL"
        flagged_mark = [mark for mark in marks if mark <= 40]

        highest_marks.append(highest)
        lowest_marks.append(lowest)
        class_averages.append(average)

        grade_book = f"""
            Student Name : {student} 
            Marks : {subjects}
            Average Mark : {average:.2f}
            Highest Mark : {highest}
            Lowest Mark : {lowest}
            Flagged Mark : {flagged_mark if flagged_mark else "None"}
            status : {status}
            """
        student_grade_book[student] = grade_book
    class_highest = max(highest_marks)
    class_lowest = min(lowest_marks)
    class_average = sum(class_averages) / len(class_averages)

    report = f"""
            Class average mark : {class_average:.2f}
            Class lowest mark : {class_lowest}
            class highest mark : {class_highest}
            """

    print("""
        Select from the below options want activity you want to perform:
        1. Search by student name
        2. Class report
        3. Student report
        4. Exit
        """)

    while True:
        query = int(input("Enter your choice: "))
        if query == 1:
            name = input("Enter student name: ").lower().strip()
            if name in stored_students:
                print(f"{name}'s performance : {stored_students[name]} ")
            else:
                print(f"Student Name : {name} doesn't exits in database")
        elif query == 2:
            print(report)
        elif query == 3:
            name = input("Enter student name: ").lower().strip()
            if name in student_grade_book:
                    print(student_grade_book[name])
            else:
                print(f"Student Name : {name} doesn't exits in database")
        elif query == 4:
                print("exiting")
                break


if __name__ == "__main__":
    stored_students()