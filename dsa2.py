class Node:
    def __init__(self, data):
        self.data=data
        self.right=None
        self.left=None
class Hospital:
    def __init__(self):
        self.root=None

    def insert(self,new_node):
        if self.root is None:
            self.root = new_node
            return 
        temp = self.root
        while True:
            if new_node.data < temp.data:
                if temp.left is None:
                    temp.left = new_node
                    return
                else:
                    temp=temp.left

            elif new_node.data>temp.data:
                if temp.right is None:
                    temp.right =new_node
                    return
                else:
                    temp=temp.right
            else:
                print("Duplicate Token ")
                return 

    def search(self,value):
        temp=self.root
        while temp is not None:
            if temp.data==value:
                print("Token found")
                return 
            elif value<temp.data:
                temp=temp.left
            else:
                temp=temp.right
        print("Token Not found")

    def inorder(self,temp):
        if temp is not None:
            self.inorder(temp.left)
            print(temp.data, end=" ")
            self.inorder(temp.right)

    def preorder(self,temp):
        if temp is not None:
            print(temp.data,end=" ")
            self.preorder(temp.left)
            self.preorder(temp.right)

    def postorder(self,temp):
        if temp is not None:
            self.postorder(temp.left)
            self.postorder(temp.right)
            print(temp.data,end=" ")

    def min(self):
        temp = self.root
        if temp is None:
            return None

        while temp.left is not None:
            temp=temp.left
        return temp.data
    def max(self):
        temp = self.root
        if temp is None:
            return None
        while temp.right is not None:
            temp=temp.right
        return temp.data

    def count(self,temp):
        if temp is None:
            return 0
        return 1 + self.count(temp.left)+self.count(temp.right)
    def leaf_node(self, temp):
        if temp is None:
            return 0
        if temp.left is None and temp.right is None:
            return 1
        return self.leaf_node(temp.left)+self.leaf_node(temp.right)
    def no_leafnode(self,temp):
        return self.count(temp)-self.leaf_node(temp)
    


h = Hospital()

# Insert patient tokens
h.insert(Node(50))
h.insert(Node(30))
h.insert(Node(70))
h.insert(Node(20))
h.insert(Node(40))
h.insert(Node(60))
h.insert(Node(80))

print("Inorder:")
h.inorder(h.root)

print("\nPreorder:")
h.preorder(h.root)

print("\nPostorder:")
h.postorder(h.root)

print("\nSearch 40:")
h.search(40)

print("Smallest Token:", h.min())
print("Largest Token:", h.max())

print("Total Nodes:", h.count(h.root))
print("Leaf Nodes:", h.leaf_node(h.root))
print("Non-leaf Nodes:", h.no_leafnode(h.root))





