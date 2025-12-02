n = int(input())

e = list(map(int, input().split()))

count  = 0

for i in range(1, len(e) - 1):
    if e[i] < e[i - 1] and e[i] < e[i + 1]: 
        count += 1
    elif e[i] > e[i - 1] and e[i] > e[i + 1]:
        count += 1

print(count)

    

   

