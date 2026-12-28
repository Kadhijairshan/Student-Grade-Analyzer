import statistics

students = []

def calculate_average(marks):
    return sum(marks)/len(marks)

def calculate_grade(average):
    if average >= 75:
        return "A"

    elif average >= 65:
        return "B"

    elif average >= 50:
        return "C"

    elif average >= 35:
        return "D"

    else:
        return "F"

def add_student():

    name = input("What's your name? ").strip()

    if not name:

        print("Stuent name cannot be empty.")

        return
    
    try:

        subject_count = int(input("Enter number of subjects: "))

    except ValueError:

        print("Please enter a valid number. ")

        return

    if subject_count <= 0:

        print("Number of subject must be greater than zero.")

        return

    marks = []

    for subject_number in range(subject_count):

        try:
            mark = float(input(f"Enter mark for subject{subject_number + 1}: "))

        except ValueError:

            print("Invalid mark. Student record was not added.")

            return

        if mark < 0 or mark > 100:

            print("Marks must be between 0 and 100.")

            return

        marks.append(mark)

    average = calculate_average(marks)

    grade = calculate_grade(average)

    student = {
        "name": name,
        "marks": marks,
        "average": average,
        "grade": grade
    }        

    students.append(student)

    print("Student record added successfully.")

def display_students():

    if not students:

        print("No student records available.")

        return

    print("\nStudent records")

    for student in students:

        print(f"Name: {student['name']}") 

        print(f"Marks: {student['marks']}")

        print(f"Average: {student['average']}") 
        
        print(f"Grade: {student['grade']}")   

        print()


def search_student():

    search_by_name = input("Enter student name to search: ").strip().lower()

    for student in students:

        if student['name'].lower() == search_by_name:

            print(f"Name: {student['name']}") 
            
            print(f"Marks: {student['marks']}")
            
            print(f"Average: {student['average']}") 
                    
            print(f"Grade: {student['grade']}")   
            
            return

    print("Student not found.")

def rank_students():

    if not students:

        print("No records of student found.")

        return

    ranked_students = sorted(
        students,
        key=lambda student: student["average"],
        reverse=True
    )

    print("\nStudent Rankings")

    position = 1

    for student in ranked_students:

        print(
            f"{position}.{student['name']}"
            f"Average: {student['average']:.2f}"
        )

        position += 1

def class_statistics():

    if not students:

        print("No student records exist.")

        return
    
    averages = [student["averages"] for student in students]

    class_average = statistics.mean(averages)

    highest_average = max(averages)

    lowest_average = min(averages)

    print(f"Total students: {len(students)}")

    print(f"Class average: {class_average:.2f}")

    print(f"Highest average in Class: {highest_average:.2f}")

    print(f"Lowest average in Class: {lowest_average:.2f}")


def display_menu():

    print("\nStudent grade and performance analyzer")

    print("1. Add Student")

    print("2. Display Students")

    print("3. Search Students")

    print("4. Rank Students")

    print("5. Class Statistics")

    print("6. Exit")

def main():

    while True:

        display_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            add_student()

        elif choice == "2":

            display_students()

        elif choice == "3":

            search_student()

        elif choice == "4":

            rank_students()  

        elif choice == "5":

            class_statistics()

        elif choice == "6":

            print("Application closed.")

            break

        else:

            print("Invalid choice. Please try again later.")
                 
if __name__ == '__main__':

    main()







    

