class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, data):
        newnode = Node(data)

        if self.rear is None:
            self.front = self.rear = newnode
        else:
            self.rear.next = newnode
            self.rear = newnode

    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
        else:
            print("Treated patient:", self.front.data)
            self.front = self.front.next

            if self.front is None:
                self.rear = None

    def display(self):
        temp = self.front

        if temp is None:
            print("Queue is empty")
        else:
            while temp is not None:
                print(temp.data)
                temp = temp.next


q = Queue()

q.enqueue("Patient 1")
q.enqueue("Patient 2")
q.enqueue("Patient 3")

print("Waiting Patients:")
q.display()

q.dequeue()

print("Remaining Patients:")
q.display()
print("Thanks for visiting!")