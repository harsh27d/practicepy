class Node:
    def __init__(self,data):
        self.left = None
        self.data = data 
        self.right = None
class bst:
    def __init__(self):
        self.root = None

    def insert(self,new_node):
        if self.root is None:
            self.root = new_node
        else:
            temp = self.root 

            while True:
                if new_node.data < temp.data:
                    if temp.left is None:
                        temp.left = new_node
                        return 
                    else:
                        temp = temp.left
                else:
                    if temp.right is None:
                        temp.right = new_node
                        return 
                    else:
                        temp = temp.right 
    def inorder(self,rt):
        if rt is None:
            return 
        self.inorder(rt.left)
        print(rt.data,end=" ")
        self.inorder(rt.right)

    def preorder(self,rt):
        if rt is None:
            return 

        print(rt.data,end=" ")
        self.preorder(rt.left)
        self.preorder(rt.right)

    def postorder(self,rt):
        if rt is None:
            return 
        self.postorder(rt.left)
        self.postorder(rt.right)
        print(rt.data,end=" ")

    def finminmax(self):
        temp = self.root
        while temp.left:
            temp = temp.left 
        print("Minimum value", temp.data)
        temp = self.root
        while temp.right:
            temp = temp.right

        print("Maximum value",temp.data)

# Main program
b1 = bst()

b1.insert(Node(100))
b1.insert(Node(10))
b1.insert(Node(450))
b1.insert(Node(0))
b1.insert(Node(65))
b1.insert(Node(300))
b1.insert(Node(500))
b1.insert(Node(50))
b1.insert(Node(70))

b1.inorder(b1.root)
print("\n")
b1.preorder(b1.root)
print("\n")
b1.postorder(b1.root)