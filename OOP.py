# My first Python file on GitHub
class Student:
    def __init__ (self,name,marks):
        self.name = name
        self.marks = marks
    def display_info(self):
        print(f"Student Name = {self.name}, Student Marks = {self.marks}")
s1 = Student('Manya',95)
s2 = Student("Deepika",96)
s3 = Student("Aakanksha",92)
s1.display_info()
s2.display_info()
s3.display_info()
