class School:
    def __init__(self, name, foundation_year):
        self.name = name
        self.foundation_year = foundation_year
        self.students = []
        self.teachers = {}
    def add_new_student(self, student_name, student_class):
        student = {
            "name": student_name,
            "class": student_class
        }
        self.students.append(student)
    def add_new_teacher(self, teacher_name, major):
        self.teachers[teacher_name] = major
    def view_student_list(self):
        print("Student List:")
        for student in self.students:
            print(student["name"], "-", student["class"])
    def view_teacher_list(self):
        print("Teacher List:")
        for teacher, major in self.teachers.items():
            print(teacher, "-", major)

school = School("Amsterdam School", 1980)

school.add_new_student("Ali", "Class 5")
school.add_new_student("Ayse", "Class 6")

school.add_new_teacher("Mehmet", "Math")
school.add_new_teacher("Fatma", "Science")

school.view_student_list()
school.view_teacher_list()
