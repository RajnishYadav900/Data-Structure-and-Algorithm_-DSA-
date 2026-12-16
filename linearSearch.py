from Array1 import Array
def linearSearch(arr,target):
    n=len(arr)
    for i in range(n):
        if arr[i]==target:
            return True
    return False
if __name__=="__main__":
    array=Array(11)
    array=[10,51,22,18,44,31,13,55,23,64,29]
    print(linearSearch(array,7))
    print(linearSearch(array,10))     