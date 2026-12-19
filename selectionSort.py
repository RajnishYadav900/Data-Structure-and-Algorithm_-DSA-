def SelectioSort(numList):
    n=len(numList)
    for i in range(n-1):
        SmallNdx=i
        for j in range(i+1,n):
            if numList[j]<numList[SmallNdx]:
                SmallNdx=j
        tmp=numList[i]
        numList[i]=numList[SmallNdx]
        numList[SmallNdx]=tmp
        
if __name__=="__main__":
    theNumbers=[15,12,65,10,7]
    SelectioSort(theNumbers)
    print("sorted numbers are:",theNumbers)  Inser              