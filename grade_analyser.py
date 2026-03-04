#Name: Shashank Kumbhare
#Assignment: Grade Analyser
# Task 1 — Process the Scores
def process_scores(students):
    averages = {}
    for name, scores in students.items():  #grab both the name (key) and the scores
        avg = round(sum(scores) / len(scores), 2) #avg score rounded off
        averages[name] = avg
    return averages


# Task 2 — Classify the Grades
def classify_grades(averages):
    classified = {}
    for name, avg in averages.items():  #loops through name and avg.
        # Define thresholds inside the function
        grade_A = 90
        grade_B = 75
        grade_C = 60

        if avg >= grade_A:
            grade = "A"
        elif avg >= grade_B:
            grade = "B"
        elif avg >= grade_C:
            grade = "C"
        else:
            grade = "F"

        classified[name] = (avg, grade)
    return classified


# Task 3 — Generate the Report (formatted version)
def generate_report(classified, passing_avg=70):
    print("===== Student Grade Report =====")
    passed_count = 0
    failed_count = 0

    for name, (avg, grade) in classified.items():
        status = "PASS" if avg >= passing_avg else "FAIL"
        if status == "PASS":
            passed_count += 1
        else:
            failed_count += 1
        # Format with fixed spacing
        print(f"{name:<10} | Avg: {avg:<5} | Grade: {grade} | Status: {status}")

    total_students = len(classified)
    print("================================")
    print(f"Total Students : {total_students}")
    print(f"Passed         : {passed_count}")
    print(f"Failed         : {failed_count}")
    return passed_count


# Main block
if __name__ == "__main__":
    students = {
        "Shashank": [85, 90, 78],
        "Vinod": [60, 65, 58],
        "Anuja": [92, 88, 95],
        "Ketki": [70, 72, 68],
        "Shaunak": [88, 92, 90]
    }

    averages = process_scores(students)
    classified = classify_grades(averages)
    total_passed = generate_report(classified)

    print(f"Total students passed: {total_passed}")