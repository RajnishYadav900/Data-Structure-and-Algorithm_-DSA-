class CustomerQueue:
    def __init__(self):
        self.queue=[]
        
    def enqueue(self,customer):
        self.queue.append(customer)
        
    def dequeue(self):
        if len(self.queue)==0:
            print("no customer in queue.")
        print(self.queue.pop(0))
        
    def display(self):
        if len(self.queue)==0:
            print("queue is empty")
        print("customer in queue:",(self.queue))        
    def peek(self):
        if len(self.queue)==0:
            print("queue is empty.")
        print("front customer:",self.queue[0]) 
    # def peek(self):   # if is_empty method is available
    #     if self.is_empty():
    #         print("queue is empty")
    #     print("front element :",(self.queue[0]))               
        
cq=CustomerQueue()
cq.enqueue("rajnish")                    
cq.enqueue("abishek")                    
cq.enqueue("sita")
cq.dequeue()
cq.display()
cq.peek()                    