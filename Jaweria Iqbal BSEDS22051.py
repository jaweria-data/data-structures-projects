# Question no 1
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node ( data )
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
        new_node.prev = temp

    def rotate(self, k):
        if k == 0:
            return

        # Traverse the list to find the kth node
        current = self.head
        count = 1
        while count < k and current:
            current = current.next
            count += 1

        if not current:  # If k is greater than the length of the list
            return

        # The new head is the kth node
        new_head = current

        # Traverse to the end of the list
        last = self.head
        while last.next:
            last = last.next

        # Make the list circular temporarily
        last.next = self.head
        self.head.prev = last

        # Break the circular list from new head
        new_head.prev.next = None
        new_head.prev = None

        # Set the new head
        self.head = new_head

    def print_list(self):
        temp = self.head
        while temp:
            print ( temp.data, end=' ' )
            temp = temp.next
        print ()


# Example usage:
dll = DoublyLinkedList ()
dll.append ( 1 )
dll.append ( 2 )
dll.append ( 3 )
dll.append ( 4 )
dll.append ( 5 )

print ( "Original list:" )
dll.print_list ()

dll.rotate ( 3 )

print ( "List after rotation by 3:" )
dll.print_list ()

# Question no 3

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None

    def insert_sorted(self, value):
        new_node = Node ( value )

        # Case 1: List is empty
        if not self.head:
            self.head = new_node
            new_node.next = self.head
            return

        # Case 2: Insert before the head (smallest value or first node)
        if value <= self.head.data:
            temp = self.head
            while temp.next != self.head:  # Find the last node
                temp = temp.next
            temp.next = new_node  # Last node points to new node
            new_node.next = self.head  # New node points to current head
            self.head = new_node  # Update head
            return

        # Case 3: Insert somewhere in the middle or end
        current = self.head
        while current.next != self.head and current.next.data < value:
            current = current.next

        new_node.next = current.next  # New node points to the next node
        current.next = new_node  # Current node points to new node

    def print_list(self):
        if not self.head:
            print ( "List is empty" )
            return
        temp = self.head
        while True:
            print ( temp.data, end=' ' )
            temp = temp.next
            if temp == self.head:
                break
        print ()


# Example usage:
cll = CircularLinkedList ()
cll.insert_sorted ( 5 )
cll.insert_sorted ( 2 )
cll.insert_sorted ( 8 )
cll.insert_sorted ( 1 )

print ( "Circular linked list after insertions:" )
cll.print_list ()



