arr=[2,3,1,3,4,5,6,2]
k=3

def max_subarray(k,arr):
    window_sum=0
    max_sum=0

    for i in range(k):
        window_sum+=arr[i]
    max_sum=window_sum

    for i in range(k,len(arr)):
        window_sum+=arr[i]
        window_sum-=arr[i-k]

        if window_sum> max_sum:
            max_sum = window_sum
    return max_sum

print(max_subarray(k,arr))