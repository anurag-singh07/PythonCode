class Student:
    grade = 0
    total_students = 0

    def __init__(self, name, grade):
        self.name = name
        self.grade = grade
        Student.total_students += 1

    def update_grade(self, grade):
        grade = grade


s1 = Student("Alice", 85)
s2 = Student("Bob", 90)

s1.update_grade(95)

print(s1.grade)  
print(Student.total_students)




