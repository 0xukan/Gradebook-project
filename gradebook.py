import csv
import sys
from statistics import mean, median

def  get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"    
    else:
        return "F"

def get_student_score(student):
    return student["score"]

def main():
    print("Gradebook program started! ")

    if len(sys.argv) < 2:
        print("Usage: python gradebook.py students.csv")
        return
    filename = sys.argv[1]
    students = []
    try:
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)
        
            for row in reader:
                try:
                    row["score"] = int(row["score"])
                except ValueError:
                    print (f"skipping {row["name"]}: score '{row["score"]}' is not a number")
                    continue
           
                students.append(row)


    except FileNotFoundError:
        print ("File not found. ")
        return
    
    for student in students:
        student["grade"] = get_grade(student["score"])
        print (f"{student["name"]} - score: {student["score"]} - Grade: {student["grade"]}")

    scores = [student["score"] for student in students]

    class_average = mean(scores)
    print(f"Class Average: {class_average}")

    class_median = median(scores)
    print (f"Class Median: {class_median}")
    print (f"students: {len(students)}")
 

    highest_score = max(students, key=get_student_score)
    lowest_score = min(students, key=get_student_score)

    print(f"Highest Scorer: {highest_score["name"]} - {highest_score ["score"]}")
    print(f"Lowest Scorer: {lowest_score["name"]} - {lowest_score ["score"]}")

    students.sort(key=get_student_score, reverse=True)


    with open ("report.txt", "w") as file:
        file.write ("STUDENT GRADE REPORT\n")
        file.write("=====================\n")

        for student in students :
            file.write (
                f"{student["name"]} - Score: {student["score"]} - Grade: {student["grade"]}\n"
        )
print("Report saved to report.txt")

if __name__ == "__main__":
    main()

        