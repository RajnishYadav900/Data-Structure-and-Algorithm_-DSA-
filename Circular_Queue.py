from Array1 import Array
class CircularQueue:
    def __init__(self,maxSize):
        self._count=0
        self._front=0
        self._back=maxSize -1
        self._qArray=Array(maxSize)
        
    def isEmpty(self):
        return self._count==0
    def isFull(self):
        return self._count==len(self._qArray)
    def __len__(self):
        return self._count
    def enqueue(self,item):
        assert not self.isFull(),"cannot enqueue to a full name"
        maxSize=len(self._qArray)
        self._back=(self._back+1)% maxSize
        self._qArray[self._back]=item
        self._count += 1
        
    def dequeue(self):
        assert not self.isEmpty(),"cannot dequeue from an empty"
        item=self._qArray[self._front]
        maxSize=len(self._qArray)
        self._front=(self._front+1) % maxSize
        self._count -=1
        return item
    
if __name__=="__main__" :
    Q=CircularQueue(8)
    Q.enqueue(28)   
    Q.enqueue(2)   
    Q.enqueue(12)   
        
    Q.enqueue(7)   
    Q.enqueue(5) 
    print(Q.dequeue())  
    print(Q.dequeue())  
    print(Q.dequeue())  
    print(Q.dequeue())  
    print(Q.dequeue())
    
    Q.enqueue(55)
    print(Q.dequeue())  
            