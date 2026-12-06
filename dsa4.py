
class Node:
    def __init__(self, data, priority):
        self.data = data
        self.priority = priority
        self.next = None


class PriorityQueue:
    def __init__(self):
        self.front = None

    def enqueue(self, data, priority):
        newnode = Node(data, priority)

        if self.front is None or priority < self.front.priority:
            newnode.next = self.front
            self.front = newnode
        else:
            temp = self.front

            while temp.next is not None and temp.next.priority <= priority:
                temp = temp.next

            newnode.next = temp.next
            temp.next = newnode

    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
        else:
            print("Treated patient:", self.front.data)
            self.front = self.front.next

    def display(self):
        temp = self.front

        if temp is None:
            print("Queue is empty")
        else:
            while temp is not None:
                print(temp.data, "Priority:", temp.priority)
                temp = temp.next


q = PriorityQueue()

q.enqueue("Patient 1", 3)
q.enqueue("Patient 2", 1)
q.enqueue("Patient 3", 2)
q.enqueue("Patient 4", 4)

print("Waiting Patients:")
q.display()

q.dequeue()

print("Remaining Patients:")
q.display()
