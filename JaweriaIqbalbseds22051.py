# Question NO 1
# Node class to represent each element in the linked list
class Node:
    def __init__(self, data):
        self.data = data  # Data part of the node
        self.next = None  # Pointer to the next node


# Queue class using Linked List
class Queue:
    def __init__(self):
        self.front = None  # Points to the front node
        self.tail = None  # Points to the tail (previously rear) node

    # Enqueue operation: Add an element to the tail of the queue
    def enqueue(self, data):
        new_node = Node(data)

        if self.tail is None:  # If the queue is empty
            self.front = self.tail = new_node
            print(f"Enqueued {data}")
            return

        # Otherwise, add the new node at the end and change the tail
        self.tail.next = new_node
        self.tail = new_node
        print(f"Enqueued {data}")

    # Dequeue operation: Remove an element from the front of the queue
    def dequeue(self):
        if self.front is None:  # If the queue is empty
            print("Queue is empty, cannot dequeue.")
            return None

        temp = self.front
        self.front = temp.next

        if self.front is None:  # If the queue becomes empty after dequeue
            self.tail = None
            print(f"Dequeued {temp.data}. Queue is now empty. None")
        else:
            print(f"Dequeued {temp.data}")

        return temp.data

    # Display operation: Show the elements in the queue
    def display(self):
        if self.front is None:
            print("Queue is empty. None")
            return

        temp = self.front
        while temp:
            print(temp.data, end=" <- ")
            temp = temp.next
        print("None")


# Driver code to demonstrate the operations
if __name__ == "__main__":
    q = Queue()

    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)

    q.display()

    q.dequeue()
    q.dequeue()

    q.display()

    q.enqueue(40)
    q.display()

    q.dequeue()
    q.dequeue()

    q.display()

# Question no 3

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.tail = None

    # Enqueue operation
    def enqueue(self, data):
        new_node = Node ( data )

        try:
            # Always set the next of the current tail to the new node
            self.tail.next = new_node
        except AttributeError:
            # This exception occurs when self.tail is None (empty queue)
            self.front = new_node

        # Move the tail to the new node
        self.tail = new_node
        print ( f"Enqueued {data}" )

    # Dequeue operation
    def dequeue(self):
        try:
            # Remove from the front
            dequeued_data = self.front.data
            self.front = self.front.next

            # If the queue becomes empty, set tail to None
            self.tail = self.tail if self.front else None

            print ( f"Dequeued {dequeued_data}" )
            return dequeued_data
        except AttributeError:
            # This exception occurs when self.front is None (empty queue)
            print ( "Queue is empty, cannot dequeue." )
            return None

    # Peek operation: Returns the front element without removing it
    def peek(self):
        try:
            return self.front.data
        except AttributeError:
            # If the queue is empty, handle the exception
            print ( "Queue is empty, nothing to peek." )
            return None

    # Display operation: Show the elements in the queue
    def display(self):
        current_node = self.front
        result = []

        while current_node:
            result.append ( current_node.data )
            current_node = current_node.next

        print ( " <- ".join ( map ( str, result ) ) + " <- None" if result else "Queue is empty." )


# Driver code to demonstrate the operations
if __name__ == "__main__":
    q = Queue ()

    q.enqueue ( 10 )
    q.enqueue ( 20 )
    q.enqueue ( 30 )

    q.display ()

    print ( f"Front element is: {q.peek ()}" )

    q.dequeue ()
    q.display ()

    q.enqueue ( 40 )
    q.display ()

    print ( f"Front element is: {q.peek ()}" )
