
class Student:
    def __init__(self, rollno, name, marks):
        self.rollno = rollno
        self.name = name
        self.marks = marks

    def display(self):
        print("Roll No:", self.rollno)
        print("Name:", self.name)
        print("Marks:", self.marks)


class StudentManagement:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        print("Student Added Successfully")

    def display_students(self):
        for student in self.students:
            student.display()
            print("----------------")

    def search_student(self, rollno):
        for student in self.students:
            if student.rollno == rollno:
                student.display()
                return

        print("Student Not Found")

    def delete_student(self, rollno):
        for student in self.students:
            if student.rollno == rollno:
                self.students.remove(student)
                print("Student Deleted")
                return

        print("Student Not Found")


s1 = StudentManagement()

s1.add_student(Student(101, "Rahul", 85))
s1.add_student(Student(102, "Amit", 90))

s1.display_students()

s1.search_student(101)

s1.delete_student(102)

s1.display_students()
