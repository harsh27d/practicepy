#Q1  Create a Python program for a movie ticket booking system. 
# 1. Accept the following details from the user: 
  # o Customer Name 
  # o Number of Tickets 
  # o Ticket Price 
# 2. Calculate and display the total ticket cost. 
# 3. Handle the following errors using exception handling: 
#  o Customer name should not be empty. 
#  o Number of tickets should be greater than 0. 
#  o Ticket price should be greater than 0. 
#  o Invalid input type. 

try:
    name = input("Enter Name: ")
    if name == "" or name.isdigit():
        raise ValueError("Name cannot be empty or Must not be numerical")
    tickets = int(input("How many tickets you want: "))
    if tickets <= 0:
        raise ValueError("Tickets must be greater than 0")
    price = float(input("Enter Ticket Price: "))
    if price <= 0:
        raise ValueError("Price must be greater than 0")
    total = tickets * price
    
    print("Customer Name:", name)
    print("Number of Tickets:", tickets)
    print("Ticket Price:", price)
    print("Total Cost:", total)

except ValueError as e:
    print("Error:", e)
except Exception:
    print("Invalid Input!")