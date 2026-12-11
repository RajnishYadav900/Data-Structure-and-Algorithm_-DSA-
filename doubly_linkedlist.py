class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
        
    def get_data(self):
        return self.data
    def get_next(self):
        return self.next
    def set_data(self,new_data):
        self.data=new_data
    def set_next(self,new_next):
        self.next=new_next
    def get_prev(self):
        return self.prev
    def set_prev(self,new_prev):
        self.prev=new_prev 
        
class Doublylinkedlist:
    def __init__(self):
        self.head=None  
    def add(self,data):
        new_node =Node(data)
        new_node.next=self.head
        self.head=new_node
        
    def display(self):
        temp=self.head
        while temp:
            print(temp.data, end="->")
            temp=temp.next
        print("None")        
        
if __name__ == "__main__":
    dl=Doublylinkedlist()
    dl.add(21)                   
    dl.add(41)                   
    dl.add(42) 
    dl.display()                  
         