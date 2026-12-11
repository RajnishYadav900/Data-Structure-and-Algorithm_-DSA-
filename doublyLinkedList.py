class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
        
class Doublylinkedlist:
    def __init__(self):
        self.head=None  
    def add(self,data):
        new_node =Node(data)
        if self.head is not None:
            self.head.prev=new_node
        new_node.next=self.head
        self.head=new_node    
    
    def insert_middle(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            return
        slow=self.head
        fast=self.head
        while fast.next and fast.next.next:
            slow=slow.next
            fast=fast.next.next 
        new_node.next=slow.next 
        new_node.prev=slow
        if slow.next:
                slow.next.prev=new_node
        slow.next=new_node      
        
    def forward_traverse(self):
        current=self.head
        while current:
            print(current.data, end=" <-> ")
            current=current.next
        print("None")        
        
if __name__ == "__main__":
    dl=Doublylinkedlist()
    dl.add(21)                   
    dl.add(41)                   
    dl.add(43) 
    dl.add(50) 
    dl.forward_traverse()
    dl.insert_middle(42)
    print("after inserting middle node")
    dl.forward_traverse()                 
         