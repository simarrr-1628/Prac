stack = []

stack.append(10)
stack.append(20)
stack.append(30)
print("Stack after pushes:", stack)  

if stack:
    print("Top element:", stack[-1])  

print("Popped:", stack.pop())        
print("Popped:", stack.pop())        

print("Is stack empty?", len(stack) == 0)  
