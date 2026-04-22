from dataclasses import dataclass, field

@dataclass(order=True)
class Student:
    id: int
    name: str
    major: str
    courses: list[str] = field(default_factory=list)

    def enroll(self, course: str):
        self.courses.append(course)
    def total_courses(self):
        return len(self.courses)

def main():
    s1 = Student(1, "Landon Butler", "Computer Science")
    s2 = Student(2, "Alice Smith", "Biology")
    s3 = Student(3, "Bob Johnson", "Math")

    s1.enroll("CS 1410")
    s1.enroll("CS 2420")

    s2.enroll("BIO 1010")
    s2.enroll("CHEM 1210")

    s3.enroll("MATH 1210")
    s3.enroll("PHYS 1010")

    print(s1)
    print(s2)
    print(s3)

    print(s1 > s2)
    print(s2 < s3)

if __name__ == "__main__":
    main()