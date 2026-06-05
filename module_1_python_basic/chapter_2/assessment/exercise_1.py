class Student:
    def __init__(self, name, marks):
        self.__name = name          
        self.__marks = marks        

    def __str__(self):
        return f"Student(Name={self.__name}, Marks={self.__marks})"

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks. Marks must be between 0 and 100.")

    def get_marks(self):
        return self.__marks


student1 = Student("David", 85)
student2 = Student("John", 92)

print(student1)
print(student2)

print("\nAfter updating marks:")
student1.set_marks(95)
print(student1)

student1.set_marks(-120)

print("Current Marks:", student1.get_marks())
