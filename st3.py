class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            return "Stack Underflow (Empty)"
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return "Stack is Empty"
        return self.items[-1]

    def size(self):
        return len(self.items)

s = Stack()
s.push(5)
s.push(15)
print("Top:", s.peek())    
print("Popped:", s.pop())  
