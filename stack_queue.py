n=int(input("enter the number of stack element:"))
stack=[]
print("enter stack element:")
for i in range(n):
    stack.append(int(input()))
    
m=int(input("enter the number of queue element:"))
queue=[]
print("enter queue element:")
for i in range(n):
    queue.append(int(input()))
    
stack=stack[::-1]
queue=queue

if stack == queue:
    print("stack and queue are same.")
else:
    print("stack and queue are not same.")    
    
        