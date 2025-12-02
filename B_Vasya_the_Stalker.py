n = int(input())
score = list(map(int, input().split()))


amazing = 0
best = score[0]
worst = score[0]


for i in range(1, n):
    if score[i] > best:
        best = score[i]
        amazing += 1
        
    elif score[i] < worst:
        worst = score[i]
        amazing += 1



print(amazing)

