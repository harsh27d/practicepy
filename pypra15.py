employees = []

# Insert 10 employees
for i in range(10):
    eid = int(input("Enter Employee ID: "))
    name = input("Enter Employee Name: ")

    employees.append([eid, name])


# Sort employees according to ID
employees.sort()


# Binary Search
def binary_search(employees, x):
    low = 0
    high = len(employees)-1

    while low <= high:
        mid = (low + high)//2

        if employees[mid][0] == x:
            return mid
        elif employees[mid][0] < x:
            low = mid+1
        else:
            high = mid-1

    return -1


# Search employee
x = int(input("Enter Employee ID to search: "))

result = binary_search(employees, x)

if result != -1:
    print("Employee Found:", employees[result])
else:
    print("Employee Not Found")


# Reverse output
print("Employees in Reverse Order:")

for i in range(len(employees)-1, -1, -1):
    print(employees[i])