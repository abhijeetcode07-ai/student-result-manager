import csv
from datetime import datetime

def main():
    today = datetime.today()
    while True:
        print("\n1. Add student result")
        print("2. View all results")
        print("3. View results by grade")
        print("4. Search by student name")
        print("5. Class summary")
        print("6. Exit")

        command = input("Choose a command and enter command number (or done t finish) : ").strip()
        if command == "6":
            break
        elif command in ["1","2","3","4","5"]:
            if command == "1":
                name = input("Name : ").strip().title()
                subject = input("Subject : ")
                while True:
                    try:
                        marks = int(input("Marks : "))
                        if marks >= 90:
                            grade = "A+"
                        elif marks >= 80:
                            grade = "A"
                        elif marks >= 70:
                            grade = "B"
                        elif marks >= 60:
                            grade = "C"
                        else:
                            grade = "F"
                        break
                    except ValueError:
                        print("Marks must be an integer.")
                        continue
                
                with open("results.csv", "a", newline="") as file:
                    writer = csv.DictWriter(file, fieldnames=["name","subject","marks","grade","date"])

                    with open("results.csv") as check:
                        if not check.read():
                            writer.writeheader()

                    writer.writerow({"name" : name, "subject" : subject, "marks" : marks, "grade" : grade, "date" : datetime.strftime(today, "%Y-%m-%d")})
            
            elif command == "2":
                with open("results.csv") as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        print(f"Name : {row['name']}")
                        print(f"Subject : {row['subject']}")
                        print(f"Score : {row['marks']}")
                        print(f"Grade : {row['grade']}")
                        print(f"Date : {row['date']}")
                        print("-------------------------------")
            
            elif command == "3":
                Grade = input("Enter grade to filter by : ").strip().title()
                with open("results.csv") as file:
                    reader = csv.DictReader(file)
                    found = False
                    for row in reader:
                        if row["grade"] == Grade:
                            found = True
                            print(f"{row['name']} - {row['subject']} - {row['marks']} - {row['grade']}")
                            print("------------------------------------------------------")
                    if not found:
                        print("\nThere is no student with this grades.")
            
            elif command == "4":
                name_search = input("Enter the student name for searching : ")
                with open("results.csv") as file:
                    reader = csv.DictReader(file)
                    found = False
                    for row in reader:
                        if row["name"] == name_search:
                            found = True
                            print(f"{row['name']} - {row['subject']} - {row['marks']} - {row['grade']}")
                            print("------------------------------------------------------")
                    if not found:
                        print("\nNo student with this name.")

            else:
                with open("results.csv") as file:
                    reader = csv.DictReader(file)
                    rows = list(reader)

                    total_marks = 0
                    total_students = 0

                    for row in rows:
                        total_students += 1
                        total_marks += int(row["marks"])
                    
                    high_scorer = max(rows, key=lambda x: x["marks"])
                    low_scorer = min(rows, key=lambda x: x["marks"])

                    print(f"Total Students : {total_students}")
                    print(f"Class Average : {round(total_marks/total_students, 1)}")
                    print(f"Highest Marks : {high_scorer['name']} - {high_scorer['marks']}")
                    print(f"Lowest Marks : {low_scorer['name']} - {low_scorer['marks']}")
                    
        else:
            print("Please enter command number only !")
            continue

main()
