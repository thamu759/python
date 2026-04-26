arr=[-2,1,4,2,5,6,-3]

def max_subarray(arr):
    max_sum=float('-inf')
    current_sum=0

    for num in arr:
        current_sum+=num
        if current_sum>max_sum: 
            max_sum=current_sum
        if current_sum<0:
            current_sum=0
    return max_sum
    
print(max_subarray(arr))