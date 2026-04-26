s="education"
count=0
for ch in s:
    if ch in "aeiouAeiou":
        count += 1
print("Vowels:",count)