
class Queue:
    def __init__(self):  # Correcting the constructor method name
        self.values = []

    def enqueue(self, x):  # Adding self as the first parameter for methods
        self.values.append(x)

    def dequeue(self):
        if len(self.values) > 0:  # Check if the queue is not empty
            front = self.values[0]
            self.values = self.values[1:]
            return front
        else:
            print("Queue is empty")  # Handle empty queue scenario
        
# Creating an instance of Queue
q = Queue()

# Enqueueing an element
q.enqueue(80)
q.enqueue(20)
q.enqueue(30)
print(values)
dequeued_value = q.dequeue()  # This will return 10
print(dequeued_value)
