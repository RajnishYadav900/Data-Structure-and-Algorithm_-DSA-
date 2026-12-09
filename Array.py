from array import *
s=array('i',[2,3,7,5,6,9])
print(s)
print(s.buffer_info()) #address of array and its size
s.reverse()
print(s)
print(s[0])

# for i in range(6):
#     print(s[i])
    
for i in s:
    print(i)  