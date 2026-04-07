# List for student names
student_names = []

# Dictionary for courses
courses = {}

# Dictionary for skills
skills_data = {}

# Function 1: Student Name (List)
def student_name():
    n = int(input("Enter number of students: "))
    
    for i in range(n):
        name = input("Enter student name: ")
        student_names.append(name)
    
    print("Student Names:", student_names)


# Function 2: Course (Dictionary)
def student_course():
    for name in student_names:
        course = input(f"Enter course for {name}: ")
        courses[name] = course
    
    print("Courses:", courses)


# Function 3: Unique Skills (Set)
def unique_skills():
    for name in student_names:
        s = set()
        n = int(input(f"Enter number of skills for {name}: "))
        
        for i in range(n):
            skill = input("Enter skill: ")
            s.add(skill)
        
        skills_data[name] = s
    
    print("Skills:", skills_data)


# Function 4: Student Info (Tuple)
def student_info():
    for name in student_names:
        age = int(input(f"Enter age for {name}: "))
        info = (name, age, courses.get(name, "No Course"))
        
        print("Student Info:", info)


# Calling functions
student_name()
student_course()
unique_skills()
student_info()
