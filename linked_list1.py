class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
class Singlylinkedlist:
    def __init__(self):
        self.head=None
      
    def append(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            return
        temp=self.head
        while temp.next:
            temp=temp.next
        temp.next=new_node
    def search(self,value):
        temp=self.head
        position=1
        while temp:
            if temp.data==value:
                print(f"data {value} found at position {position}")
                return
            temp=temp.next
            position+=1
        print("data not found.")    
            
    def display(self):
        temp=self.head
        while temp:
            print(temp.data, end=" -> ")
            temp=temp.next
        print("None")      
        
if __name__=="__main__": 
    sl=Singlylinkedlist()
    sl.append(5)                     
    sl.append(50)                     
    sl.append(45)                     
    sl.append(32)                     
    sl.append(15)
    print("dispaly:")
    sl.display() 
    # sl.search(45)                     