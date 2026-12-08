from Array1 import Array
def binarySearch(arr,target):
    low=0
    high=len(arr)-1
    
    while low<=high:
        mid=(high+low)//2
        if arr[mid]==target:
            return True
        elif target<arr[mid]:
            high=mid-1
        else:
            low=mid+1
            
    return False  
if __name__=="__main__":
    array=Array(11)
    array=[2,4,6,8,7,5,40,15,34,21,90]
    print(binarySearch(array,10))              