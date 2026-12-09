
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

    def delete(self):
        if self.head is None:
            print("List is empty")
        else:
            temp = self.head

            if temp.next is None:
                self.head = None
            else:
                while temp.next is not None:
                    temp = temp.next

                temp.prev.next = None

            print("Deleted successfully")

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

d.delete()

print("After Deletion:")
d.display()

