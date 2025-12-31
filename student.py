import sys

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

    if 90 <= average <= 100:
        grade = "S"
    elif 80 <= average < 90:
        grade = "A"
    elif 65 <= average < 80:
        grade = "B"
    elif 50 <= average < 65:
        grade = "C"
    elif 40 <= average < 50:
        grade = "D"
    else:
        grade = "F"

    print("***** STUDENT DETAILS *****")
    print("Name:", name)
    print("Department:", department)
    print("Semester:", semester)
    print("Average:", round(average, 2))
    print("Grade:", grade)

if __name__ == "__main__":
    main()
