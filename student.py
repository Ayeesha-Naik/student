# student.py
import sys

def calculate_grade(average):
    if 90 <= average <= 100:
        return "S"
    elif 80 <= average < 90:
        return "A"
    elif 65 <= average < 80:
        return "B"
    elif 50 <= average < 65:
        return "C"
    elif 40 <= average < 50:
        return "D"
    else:
        return "F"

def main():
    if len(sys.argv) < 7:
        print("Usage: python student.py <name> <department> <semester> <marks1> <marks2> <marks3>")
        return

    name = sys.argv[1]
    department = sys.argv[2]
    semester = sys.argv[3]

    marks1 = int(sys.argv[4])
    marks2 = int(sys.argv[5])
    marks3 = int(sys.argv[6])

    average = (marks1 + marks2 + marks3) / 3
    grade = calculate_grade(average)

    print("***** STUDENT DETAILS *****")
    print("Name:", name)
    print("Department:", department)
    print("Semester:", semester)
    print("Average:", round(average, 2))
    print("Grade:", grade)

if __name__ == "__main__":
    main()
