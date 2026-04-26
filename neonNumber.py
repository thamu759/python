n=9

square=n*n
digits_sum =0

while square > 0:
    digit = square % 10
    digits_sum+=digit
    square = square // 10

if digits_sum == n:
    print("Neon Number")
else:
    print("Not a NeonNumber")