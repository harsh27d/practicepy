# Create an Employee class with a constructor to store Employee ID and Name. (5)
# Create an object and display employee details. (5)

import datetime


class Employee:
    def __init__(self, empid,name,salary):
        self.empid=empid
        self.name=name
        self._salary=salary
        self.joining_date=datetime.datetime.now()

    def display(self):
        print("EMPID: ",self.empid)
        print("EMP Name: ", self.name)
        print("Salary: ", self._salary)
        print("Joining Date:", self.joining_date)
        

    def getter(self):
        return self._salary
    def setter(self,salary):
        try:
            if self._salary<=0:
                raise ValueError("Invalid value")
            
            self._salary=salary 

        except ValueError as e:
            print("Error ",e)
    



    def calculate_bonus(self):
        if self._salary>=50000:
             return self._salary * 20 / 100
        elif self._salary>=30000:
             return self._salary * 10 / 100
        else:
            return self._salary * 5 / 100



class Department:
    def __init__(self):
        self.employee=[]

    def add_employee(self,name):
        self.employee.append(name)

    def display(self):
        for emp in self.employee:
            print(emp)

d1=Department()
d1.add_employee("Harsh")
d1.add_employee("Om")
d1.add_employee("Sumit")
d1.display()
print("\n")

s1=Employee(101,"Harsh",-50000, )
s1.display()
print("Bonus:", s1.calculate_bonus())
print("Old salary: ",s1.getter())
s1.setter(30000)
print("new salary: ",s1.getter())
print("Calculated Salary: ", s1.calculate_bonus())
s1.setter(-5000)