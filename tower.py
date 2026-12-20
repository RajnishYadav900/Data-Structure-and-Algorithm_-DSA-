def tower(n,src,dest,temp):
    if n == 1:
        print("move disk 1 from pole %s to pole %s" %(src,dest))
        return
    
    tower(n-1, src, temp, dest)
    print("move disk %d from pole %s to pole %s"%(n,src,dest))
    tower(n-1, temp, dest, src)
    
tower(4,'A','c','B')    