class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

head = None

s = input("Enter a string: ")

# Insert characters at beginning
for ch in s:
    new = Node(ch)
    new.next = head
    head = new

# Display reversed string
print("Reversed string:", end=" ")

temp = head
while temp is not None:
    print(temp.data, end="")
    temp = temp.next