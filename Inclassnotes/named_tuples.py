from collections import namedtuple

StudentBase = namedtuple("StudentBase", ["name", "age", "marks"])

class Student(StudentBase):
    name:str
    age:int
    marks:list
    
    def calculate_average_grade(self):
        total = 0
        list_length = len(self.marks)
        for mark in self.marks:
            total += mark
        return total/list_length
    
student1 = Student(name="Landon", age=22, marks=[90,91,100,85,75,95,100])
average_grade = student1.calculate_average_grade()
print(f"Average Grade: {average_grade:.2f}")



