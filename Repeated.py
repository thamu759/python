s="thamotharan"
seen = set()

for ch in s:
    if ch in seen:
        print(ch,end=" ")
    else:
        seen.add(ch)