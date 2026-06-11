class Student:
    def __init__(self,name,student_id):
          self.name=name
          self.student_id=student_id
          self.eng_quiz=[]
          self.math_quiz=[]
          self.science_quiz=[]
    def __str__(self):
        total=self.get_total_score()
        avg=self.get_avg_score()
        return (f"Name : {self.name}, ID : {self.student_id}\n"
                f"English quiz score : {self.eng_quiz}, Mathematics quiz score : {self.math_quiz}, Science quiz score: {self.science_quiz},\n"
                f"Total : {total}, average : {avg:.1f}")
    def set_eng_quiz(self,scores):
        self.eng_quiz=scores
    def set_math_quiz(self,scores):
        self.math_quiz=scores
    def set_science_quiz(self,scores):
        self.science_quiz=scores

    def get_name(self):
        return self.name
    def get_student_id(self):
        return self.student_id
    def get_eng_quiz(self):
        return self.eng_quiz
    def get_math_quiz(self):
        return self.math_quiz
    def get_science_quiz(self):
        return self.science_quiz
    def get_total_score(self):
        return self.eng_quiz+self.math_quiz+self.science_quiz
    def get_avg_score(self):
        return self.eng_quiz+self.math_quiz+self.science_quiz/3  
         
name=input("Enter the student's name : ")
student_id=input("Enter the student's ID : ")
eng_quiz=int(input("Enter the student's English quiz score : "))
math_quiz=int(input("Enter the student's mathematics quiz score : "))
science_quiz=int(input("Enter the student's scinece quiz score : "))
student = Student(name,student_id,eng_quiz,math_quiz,science_quiz)
print(student)