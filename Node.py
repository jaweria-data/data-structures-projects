class Node:
    def_init_(self,data):
    self.data = data
    self.next = None
# creating Nodes
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)
node4 = Node(40)
# CONNECTING Nodes to form a list

node1.next = node2
node2.next = node3
node3.next = node4

# printing the linked list

current = node1
while current is not None:
    print(current.data,end="->")
    current = current.next
    print("None")