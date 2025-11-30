def subArray(arr,n,sum1):
    for i in range(n):
        curr_sum=arr[i]

        j=i+1
        while j<=n:
            if curr_sum==sum1:
                print("Sum found between indexes ",i,"and",j-1)

                return 1
            if curr_sum>sum1 or j==n:
                break

            curr_sum=curr_sum+arr[j]
            j+=1
    print("No subarray found")
    return 0

arr=[15,2,4,8,9,5,10,23]
n=len(arr)
sum1=23
subArray(arr,n,sum1)
