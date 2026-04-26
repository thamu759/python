n=12
sum_div=0
for i in range(1,n):
    if n % i == 0:
        sum_div+=i
    
if sum_div > n:
    print("Its a AbundantNumber")
else:
    print("Not a AbundantNumber")
