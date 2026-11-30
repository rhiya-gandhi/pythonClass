import hosconsultfee #import custom module
from datetime import datetime #to get current date time 
import threading #for threading 
import time #to use sleep function

class patient:
    def __init__(self,pname,pid,age,fee): #constructor
        self.pname = pname
        self.pid = pid
        self.__age = age #private like variable encapsulation for setter 
        self.fee = fee
        self.appointment_date = datetime.now()

    def display(self):
        # print("patient details:\n")
        print("patient name :", self.pname)
        print("patient id: ", self.pid)
        print("patient age: ", self.get_age())
        print("consultation fee: ", hosconsultfee.consultation(self.__age,self.fee)) #printing imported value
        print("appoinment date: ", self.appointment_date)
        

    def get_age(self):
        return self.__age  #use of getter to get the value without disclosing
    
    def set_age(self,age): #setter value to update or modify  
        self.__age = age
        print("patient's modified age: ", self.get_age())

    def appointment_priority(self): #method which is overridden later 
        print("normal priority appoinment \n")

    def consultation(self): #imported function
        return hosconsultfee.consultation(self.__age,self.fee) #passing values 

    def __add__(self,other): #operator overloading
        return self.fee + other.fee
    
def appoinment_report(): #threading
    print("\n generating daily report...")
    time.sleep(2)
    print("\n generated successfully")


#exception handling 
# try:
#     pid = int(input("enter patient id : "))
#     age = int(input("enter age : "))
#     if pid <= 0:
#         raise ValueError("invalid pat id")
#     if age <= 0:
#         raise ValueError("invalid age ")
#     print("patient registered ")
# except ValueError as e:
#     print("error: ", e)


class hospital: #container and adding list to it
    def __init__(self):
        self.patients = []

    def add_patients(self,patient):
        self.patients.append(patient) #adding to container

    def display_pat(self):
        for pat in self.patients:
            pat.display()

class EmergencyPatient(patient): #inheritance by child class
    def appointment_priority(self): #method overriding
        print("high priority appoinment")

p1 = patient("jiya",101,21,500)
p3 = patient("sanu",103,23,500)
p2 = EmergencyPatient("ramesh",102,66,500) #passing values to chlid class
p1.display()
p1.appointment_priority()
p2.display()
p2.appointment_priority()
print("total fee for patient 1 and 3 : ",p1+p3) #calling operator over
p1.set_age(22)

h1 = hospital() #calling chlid clas 
h1.add_patients(p1)
h1.add_patients(p2)
print("list of patients and their details : ")
h1.display_pat()

t1 = threading.Thread(target= appoinment_report) #thread creation
t1.start() #runs the report function
print("main program running")
t1.join() #waits for the report thread to finish before printing the final message
print("hospital system closed ")