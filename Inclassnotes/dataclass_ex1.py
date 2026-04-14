from dataclasses import dataclass
from typing import List

@dataclass
class Course:
    name:str
    capacity:int
    students:list

    def add_student(self, new_student):
        self.students.append(new_student)

course1 = Course("Math",30, ["John","Landon"])
course2 = Course("Science",15,[])
print(course1)
print(course2)
print("==================================")
course1.add_student("David")
course2.add_student("Al")
print(course1)
print(course2)
print("==================================="
      )


