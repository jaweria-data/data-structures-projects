# Task 1
# Node class to represent each element in the stack
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Stack class using linked list
class Stack:
    def __init__(self):
        self.head = None  # Initially, the stack is empty

    # Push operation to add an element to the stack
    def push(self, data):
        new_node = Node(data)  # Create a new node with the data
        new_node.next = self.head  # Link the new node to the current head
        self.head = new_node  # Update the head to the new node
        print(f"Pushed {data} onto the stack.")
        self.display()

    # Display stack elements
    def display(self):
        if self.head is None:
            print("Stack is empty.")
        else:
            temp = self.head
            print("Stack elements:")
            while temp:
                print(temp.data, end=" -> ")
                temp = temp.next
            print("None")

# Example usage for Task 1: Push Operation
print("Task 1: Push Operation")
stack = Stack()
stack.push(10)
stack.push(20)
stack.push(30)
stack.push(40)
# Task 2
# Node class to represent each element in the stack
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Stack class using linked list
class Stack:
    def __init__(self):
        self.head = None  # Initially, the stack is empty

    # Push operation to add an element to the stack
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Pop operation to remove an element from the stack
    def pop(self):
        if self.head is None:  # Check for stack underflow
            print("Stack Underflow! Cannot pop from an empty stack.")
            return None
        popped_node = self.head  # Store the node to be popped
        self.head = self.head.next  # Update the head to the next node
        print(f"Popped {popped_node.data} from the stack.")
        self.display()
        return popped_node.data

    # Display stack elements
    def display(self):
        if self.head is None:
            print("Stack is empty.")
        else:
            temp = self.head
            print("Stack elements:")
            while temp:
                print(temp.data, end=" -> ")
                temp = temp.next
            print("None")

#  Task 2: Pop Operation
print("Task 2: Pop Operation")
stack = Stack()

# Push initial elements (50, 60, 70, 80)
stack.push(50)
stack.push(60)
stack.push(70)
stack.push(80)

# Perform pop operations until the stack is empty
stack.pop()
stack.pop()
stack.pop()
stack.pop()
stack.pop()  # This should show stack underflow message
# TAsk no 3
# Node class to represent each element in the stack
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Stack class using linked list
class Stack:
    def __init__(self):
        self.head = None  # Initially, the stack is empty

    # Push operation to add an element to the stack
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Peek operation to view the top element without removing it
    def peek(self):
        if self.head is None:
            print("Stack is empty.")
            return None
        print("Top element:", self.head.data)
        return self.head.data

    # Display stack elements (optional)
    def display(self):
        if self.head is None:
            print("Stack is empty.")
        else:
            temp = self.head
            print("Stack elements:")
            while temp:
                print(temp.data, end=" -> ")
                temp = temp.next
            print("None")

# Example usage for Task 2: Peek Operation
print("Task 3: Peek Operation")
stack = Stack()

# Push elements (15, 25, 35, 45)
stack.push(15)
stack.push(25)
stack.push(35)
stack.push(45)

# Perform peek operation (should return 45)
stack.peek()

# Optional: Display the stack
stack.display()
# Task no 4
# Node class to represent each element in the stack
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Stack class using linked list
class Stack:
    def __init__(self):
        self.head = None  # Initially, the stack is empty

    # Check if the stack is empty
    def is_empty(self):
        return self.head is None

    # Push operation to add an element to the stack
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Pop operation to remove an element from the stack with underflow check
    def pop(self):
        if self.is_empty():
            print("Stack Underflow! Cannot pop from an empty stack.")
            return None
        popped_node = self.head
        self.head = self.head.next
        print(f"Popped {popped_node.data} from the stack.")
        return popped_node.data

    # Display stack elements (optional)
    def display(self):
        if self.head is None:
            print("Stack is empty.")
        else:
            temp = self.head
            print("Stack elements:")
            while temp:
                print(temp.data, end=" -> ")
                temp = temp.next
            print("None")

# Example usage for Task 4: Stack Underflow
print("Task 4: Stack Underflow")
stack = Stack()

# Attempt to pop from an empty stack
stack.pop()

# Push a few elements and pop them to make the stack empty again
stack.push(10)
stack.push(20)
stack.pop()
stack.pop()

# Attempt to pop again from an empty stack (should trigger underflow)
stack.pop()
