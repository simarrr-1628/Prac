from collections import deque


class Queue:

    def __init__(self):
        self.items = deque()

    def is_empty(self):
        """Check if the queue is empty."""
        return len(self.items) == 0

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        self.items.append(item)

    def dequeue(self):
        """Remove and return the item from the front of the queue."""
        if self.is_empty():
            raise IndexError("Dequeue from an empty queue")
        return self.items.popleft()

    def peek(self):
        """Return the front item without removing it."""
        if self.is_empty():
            raise IndexError("Peek from an empty queue")
        return self.items[0]

    def size(self):
        """Return the number of items in the queue."""
        return len(self.items)

    def __str__(self):
        """Return a string representation of the queue."""
        return f"Queue({list(self.items)})"



if __name__ == "__main__":
    q = Queue()

    # Add elements
    q.enqueue("Task 1")
    q.enqueue("Task 2")
    q.enqueue("Task 3")

    print("Current Queue:", q)  
    print("Front item:", q.peek())   
    print("Queue size:", q.size())  

    print("Dequeued:", q.dequeue())   
    print("Dequeued:", q.dequeue())  

    print("Queue after dequeues:", q)  
    print("Is empty?", q.is_empty())  
