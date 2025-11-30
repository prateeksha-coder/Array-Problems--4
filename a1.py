def equilibriumPoint(arr):
    leftsidesum=0
    rightsidesum=0
    n=len(arr)

    for i in range(n):
        leftsidesum=0
        rightsidesum=0
        
        for j in range(i):
            leftsidesum+=arr[j]
        
        for j in range(i+1,n):
            rightsidesum+=arr[j]
        
        if leftsidesum==rightsidesum:
            print("index=",i) 
            print("Element: ",arr[i])
    return -1

arr=[4,5,-7,0,7,2]#[-4,6,2,0,0,1,1]
equilibriumPoint(arr)