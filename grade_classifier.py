

def grade_classifier():
    name = input("Enter your name: ")
    grades = []
    grade_meaning = {}
    subjects = [ "subject1", "subject2", "subject3" ]
    for i in range(3):
        grade = float(input("Enter your grade: "))
        grades.append(grade)
    for grade in grades:
        if grade >= 80:
            grade_meaning.update({"A": grade})
        elif 70 <= grade <= 79:
            grade_meaning.update({"B": grade})
        elif 60 <= grade <= 69:
            grade_meaning.update({"C": grade})
        elif 50 <= grade <= 59:
            grade_meaning.update({"D": grade})
        elif grade <= 50:
            grade_meaning.update({"F": grade})

    average_grade  = sum(grades) / 3
    if average_grade >= 50:
        status = "Pass"
    else:
        status = "Fail"
    for grade in grades:
        if grade <= 40:
            flagged_grade = grade
        else:
            flagged_grade = "None"

    print(f"""
    Student Name: {name.title()}
    Grades : {grades}
    grade meaning: {grade_meaning}
    Average Grade : {round(average_grade, 2)}
    Status : {status}
    Flagged grade : {flagged_grade}
    """)

if __name__ == "__main__":
    grade_classifier()