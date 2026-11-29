import time
from datetime import date 
import grade 
import threading
class student:
    def __init__(self,rollno,name,marks):
        self.rollno = rollno
        self.name = name
        self.__marks = marks
        self.addmission_date = date.today()
     
    def display(self):
        print("roll no :" ,self.rollno)
        print("name :" ,self.name)
        print("marks: ", self.get_marks())
        print("Grade: ", self.calculate_grade())
        print("admission date : ", self.addmission_date,"\n")
        

    def get_marks(self):
        return self.__marks

    def set_marks(self,marks):
        if marks < 0 or marks > 100:
            raise ValueError("invalid marks")
        self.__marks = marks
        print("new_marks: ", self.get_marks())

    def calculate_grade(self):
        return grade.calculate_grade(self.__marks)

class dept:
    def __init__(self,dept_name):
        self.dept_name = dept_name
        self.students = [] #can store multiple student list in dept

    def add_stud(self,student):
        self.students.append(student) #adding each student obj in the list

    def display_stud(self):
        print("dept name :", self.dept_name)
        for student in self.students: #to show each student stored in the list
            student.display()

class merit_students(student):
    def calculate_grade(self):
        
        bonus_marks = min(self.get_marks() + 5 , 100)
        print("Marks after bonus:", bonus_marks)
        return grade.calculate_grade(bonus_marks)

def generate_report():
    print("\n Generating report...")
    time.sleep(4)
    print("\n report generated")




s1 = student(64, "rhiya",60)
s2 = merit_students(60, "jiya",40)
#s1.display()
#s2.display()
s1.set_marks(90)



#s2.set_marks(110)
print("student list with deptname: ")
d1 = dept("IT")
d1.add_stud(s1)
d1.add_stud(s2)
d1.display_stud()

t1 = threading.Thread(target=generate_report)
t1.start()
print("\n main program running")
t1.join()
print("\n main program completed ")

# Overriding means: The child class writes its own version of a function that already exists in the parent class.