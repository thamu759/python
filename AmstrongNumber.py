n=153
temp=n
sum=0
digits = len(str(n))

while temp > 0:
    digit = temp % 10
    sum+= digit ** digits
    temp = temp // 10

if sum == n:
    print("Amstrong Number")
else:
    print("Not a Amstrong Number")