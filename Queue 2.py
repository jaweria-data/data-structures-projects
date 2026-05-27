class Queue:
    def __init__(self,x):
        self.queue = []
        self.x = x

    def enqueue(self,item):
        if len(self.queue) < self.x:
            self.queue.append(item)
            print(f"Enqueued:{item}")
        else:
            print("Queue is full")

    def dequeue(self):
        if len(self.queue) > 0:
            r_item = self.queue.pop(0)
        else:
            print("Queue is empty")
            return None
    def display(self):
        if len ( self.queue ) > 0:
            print ( "Queue:", self.queue )
        else:
            print ( "Queue is empty!" )

q = Queue(5)  # Create a queue with a maximum size of 5

q.enqueue(10)
#q.enqueue(20)
#q.enqueue(30)
q.display()   # Display the current queue

q.dequeue()   # Remove the first item
q.display()   # Display the updated queue

q.enqueue(40)
q.enqueue(50)
q.enqueue(60)  # This should fill the queue
q.enqueue(70)