class Stack:
    def __init__(self,capacity):
        self.stack=[None]*capacity
        self.capacity=capacity
        self.top = -1
        
    def push(self,item):
        if self.top==self.capacity-1:
            print("stack overflow cannot push.")
            return
        self.top += 1
        self.stack[self.top] = item
        
    def pop(self):
        if self.is_empty():
            print("stack underflow cannot pop.")
            return None
        item = self.stack[self.top]
        self.top -= 1
        return item
    
    def peek(self):
        if self.is_empty():
            print("stack is empty.")
            return None
        return self.stack[self.top]

    
    def is_empty(self):
        return self.top == -1
    
    def length(self):
        return self.top + 1  
    
if __name__=="main":
    s=Stack(3)
    
    s.push(10)
    s.push(20)
    s.push(54)
    s.push(12)
    
    print(f"top element:{s.peek()}")
    
    s.pop()
    print(f"stack size:{s.length()}")     
           

