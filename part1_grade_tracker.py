# Student Grade Tracker Assignment

print("Starting Assignment...\n")

# TASK 1: DATA CLEANING-cleaning raw data because it has extra spaces and wrong format
raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]
print("----- TASK 1 OUTPUT -----\n")

name_103 = ""

for student in raw_students:
    # clean name-using strip() to remove spaces and title() to make proper names
    name = student["name"].strip().title()

    # convert roll-converting roll number from string to integer so we can use it properly
    roll = int(student["roll"])

    # convert marks-using list comprehension here to convert marks string into list (shorter way)
    marks = [int(x.strip()) for x in student["marks_str"].split(",")]

    # check name validity-checking if name contains only alphabets,i.e A-Z or a-z (no numbers or symbols)
    valid = True
    for word in name.split():
        if not word.isalpha():
            valid = False

    if valid:
        print(name, "-> Valid name")
    else:
        print(name, "-> Invalid name")

    # profile card
    print("================================")
    print(f"Student : {name}")
    print(f"Roll No : {roll}")
    print(f"Marks   : {marks}")
    print("================================")

    if roll == 103:
        name_103 = name

# special output
print("\nSpecial Output (Roll 103):")
print(name_103.upper())
print(name_103.lower())



# TASK 2: MARKS ANALYSIS
print("\n----- TASK 2 OUTPUT -----\n")

student_name = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

# grade calculation-assigning grades based on marks using if-elif conditions
for i in range(len(subjects)):
    m = marks[i]

    if m >= 90:
        grade = "A+"
    elif m >= 80:
        grade = "A"
    elif m >= 70:
        grade = "B"
    elif m >= 60:
        grade = "C"
    else:
        grade = "F"

    print(f"{subjects[i]} : {m} -> {grade}")

# total & average
total = sum(marks)
avg = round(total / len(marks), 2)

print("\nTotal Marks:", total)
print("Average:", avg)

# highest & lowest
print("Highest:", subjects[marks.index(max(marks))], max(marks))
print("Lowest:", subjects[marks.index(min(marks))], min(marks))

# input system-taking user input to add new subjects
count = 0

while True:
    sub = input("\nEnter subject (or type 'done'): ")

    if sub.lower() == "done":
        break
#using try-except so program doesn't crash if wrong input is given

    try:
        m = int(input("Enter marks (0-100): "))

        if 0 <= m <= 100:
            subjects.append(sub)
            marks.append(m)
            count += 1
        else:
            print("Invalid marks range!")

    except:
        print("Invalid input! Enter number.")

# updated average-looping through class data to calculate each student's average
new_avg = round(sum(marks) / len(marks), 2)

print("\nNew Subjects Added:", count)
print("Updated Average:", new_avg)



# TASK 3: CLASS SUMMARY
print("\n----- TASK 3 OUTPUT -----\n")

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

print("Name              | Average | Status")
print("----------------------------------------")

pass_count = 0
fail_count = 0
topper = ""
top_avg = 0
total_avg_sum = 0

for name, marks in class_data:
    avg = round(sum(marks) / len(marks), 2)
    total_avg_sum += avg

    if avg >= 60:
        status = "Pass"
        pass_count += 1
    else:
        status = "Fail"
        fail_count += 1

    if avg > top_avg:
        top_avg = avg
        topper = name

    print(f"{name:<18} | {avg:^7} | {status}")

class_avg = round(total_avg_sum / len(class_data), 2)

print("\nPassed:", pass_count)
print("Failed:", fail_count)
print("Topper:", topper, top_avg)
print("Class Average:", class_avg)



# TASK 4: STRING MANIPULATION
print("\n----- TASK 4 OUTPUT -----\n")

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# step 1
clean_essay = essay.strip()
print("Clean Essay:\n", clean_essay)

# step 2
print("\nTitle Case:\n", clean_essay.title())

# step 3
print("\nCount of 'python':", clean_essay.count("python"))

# step 4
print("\nReplaced:\n", clean_essay.replace("python", "Python 🐍"))

# step 5
sentences = clean_essay.split(". ")
print("\nSentence List:", sentences)

# step 6-printing sentences with numbering using enumerate

print("\nNumbered Sentences:")
for i, s in enumerate(sentences, 1):
    if not s.endswith("."):
        s += "."
    print(f"{i}. {s}")
