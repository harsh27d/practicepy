
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DLL:
    def __init__(self):
        self.head = None

    def insert(self, data):
        newnode = Node(data)

        if self.head is None:
            self.head = newnode
        else:
            temp = self.head

            while temp.next is not None:
                temp = temp.next

            temp.next = newnode
            newnode.prev = temp

   

    def display(self):
        temp = self.head

        while temp is not None:
            print(temp.data)
            temp = temp.next


d = DLL()

d.insert("Rahul")
d.insert("Amit")
d.insert("Rohit")

print("Employee List:")
d.display()



print("After Deletion:")
d.display()
