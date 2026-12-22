# def greet_person(name):
#     print("hello", name)

# greet_person("subash")    


def calculate_grade(marks):
    if marks>=90:
        return "A+"
    elif marks>=80:
        return "A"
    elif marks>=70:
        return "B"
    elif marks>=60:
        return "C"
    else:
        return "F"
student_marks=[95,75,85,50]
for marks in student_marks:
    grade=calculate_grade(marks)
    print(f"marks:{marks}-> grade:{grade}")



