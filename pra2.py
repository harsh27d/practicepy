import threading

import time

def task():
    for i in range(3):
        print("Task is runniing")
        time.sleep(3)

t1=threading.Thread(target=task)
t1.start()
t1.join()
print("Sucess")

