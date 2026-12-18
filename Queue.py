class Queue:
    def __init__(self):
        self._qlist=list()
    
    def isempty(self):
        return len(self)==0
    def __len__(self):
        return len(self._qlist)
    def enqueue(self,item):
        self._qlist.append(item)
        
    def dequeue(self):
            assert not self.isempty(),"cannot dequeqe from an empty."
            return self._qlist.pop(0)
        
if __name__ == "__main__":
    Q=Queue()
    Q.enqueue(28)    
    Q.enqueue(19)    
    Q.enqueue(45)    
    Q.enqueue(13)    
    Q.enqueue(7)  
        
    print(Q.dequeue())  
    print(Q.dequeue())  