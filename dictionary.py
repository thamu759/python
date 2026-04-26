arr=[1,2,5,3,2,3,5,3,2]

freq={}

for num in arr:
    if num in freq:
        freq[num]+=1
    else:
        freq[num]=1
print(freq)