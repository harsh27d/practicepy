
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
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

            while temp.next is not None:
                temp = temp.next

            if temp.prev is None:
                self.head = None
            else:
                temp.prev.next = None

            print("Deleted:", temp.data)

    def display(self):
        temp = self.head

        while temp is not None:
            print(temp.data)
            temp = temp.next


d = DoublyLinkedList()

d.insert("Student 1")
d.insert("Student 2")
d.insert("Student 3")

print("Student List:")
d.display()

d.delete()

print("Remaining Students:")
d.display()
