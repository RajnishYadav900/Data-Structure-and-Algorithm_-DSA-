def insertionSort(numList):
    n=len(numList)
    for i in range (1,n):
        value=numList[i]
        pos=i
        while pos>0 and value<numList[pos-1]:
            numList[pos]=numList[pos-1]
            pos-=1
        numList[pos]=value
        
if __name__=="__main__":
    theNumbers=[10,51,2,18,4,31,13,5,23,64,29]
    insertionSort(theNumbers)
    print("sorted numbers are:",theNumbers)            
    