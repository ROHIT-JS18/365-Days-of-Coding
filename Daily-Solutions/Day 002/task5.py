# Shortlist Students for a Job role
# Ask user to input students record and store in tuples for each record. Then Ask user to input three things he wants in the candidate- Primary Skill, Higher Education, Year of Graduation.

# Show every students record in form of tuples if matches all required criteria.
# It is assumed that there will be only one primry skill.
# If no such candidate found, print No such candidate

# Enter No of records- 2
# Enter Details of student-1
# Enter Student name- Manohar
# Enter Higher Education- B.Tech
# Enter Primary Skill- Python
# Enter Year of Graduation- 2022
# Enter Details of student-2
# Enter Student name- Ponian
# Enter Higher Education- B.Sc.
# Enter Primary Skill- C++
# Enter Year of Graduation- 2020

# Enter Job Role Requirement
# Enter Skill- Python
# Enter Higher Education- B.Tech
# Enter Year of Graduation- 2022

# Shortlist Students for a Job Role

new = []

number = int(input("Enter number of students: "))

# Step 1: Take student records
for i in range(number):

    print(f"\nEnter Details of student-{i+1}")

    name = input("Enter Student name: ")
    education = input("Enter Higher Education: ")
    skill = input("Enter Primary Skill: ")
    grad_year = int(input("Enter Year of Graduation: "))

    new.append((name, education, skill, grad_year))

record = tuple(new)

# Step 2: Take job role requirements
print("\nEnter Job Role Requirement")

req_skill = input("Enter Skill: ")
req_education = input("Enter Higher Education: ")
req_graduation = int(input("Enter Year of Graduation: "))

# Step 3: Check matching records
found = False

for student in record:

    if (student[2].lower() == req_skill.lower()
        and student[1].lower() == req_education.lower()
        and student[3] == req_graduation):

        print(student)
        found = True

# Step 4: If no candidate found
if not found:
    print("No such candidate")
