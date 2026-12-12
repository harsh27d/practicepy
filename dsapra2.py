class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next:
                temp = temp.next

            temp.next = new_node
            new_node.prev = temp

    def display(self):
        temp = self.head

        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next

        print("None")

    def delete(self, data):
        temp = self.head

        while temp:
            if temp.data == data:

                if temp.prev:
                    temp.prev.next = temp.next
                else:
                    self.head = temp.next

                if temp.next:
                    temp.next.prev = temp.prev

                print("Node deleted")
                return

            temp = temp.next

        print("Node not found")


dll = DoublyLinkedList()

dll.insert(10)
dll.insert(20)
dll.insert(30)

print("Doubly Linked List:")
dll.display()

dll.delete(20)

print("After deletion:")
dll.display()