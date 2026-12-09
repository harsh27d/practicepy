#Q2 Create a Python program to manage patient registration and consultation using multithreading. 
#     1. Create a class named Patient with: 
#         o Patient ID 
#         o Patient Name 
#         o Disease Name 
#     2. Create two threads: 
#         o Registration Thread 
#         o Consultation Thread 
#     3. The Registration Thread should display patient details. 
#     4. The Consultation Thread should display consultation status. 
#     5. Handle the following exceptions: 
#         o Patient ID should be numeric. 
#         o Patient Name should not be empty. 
#         o Disease Name should not be empty. 

import threading
class Patient:
    def __init__(self, pid, name, disease):
        self.pid = pid
        self.name = name
        self.disease = disease

    def registration(self):
        print("Patient ID:", self.pid)
        print("Patient Name:", self.name)
        print("Disease:", self.disease)

    def consultation(self):
        print("Patient", self.name, "is under consultation")
try:
    pid = input("Enter Patient ID: ")
    if not pid.isdigit():
        raise ValueError("Patient ID must be numeric")
    name = input("Enter Patient Name: ")
    if name == "" and name.isdigit():
        raise ValueError("Name cannot be empty")
    disease = input("Enter the Disease ")
    if disease == "":
        raise ValueError("Disease cannot be empty")
    p = Patient(pid, name, disease)

    t1 = threading.Thread(target=p.registration)
    t2 = threading.Thread(target=p.consultation)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

except ValueError as e:
    print("Error:", e)