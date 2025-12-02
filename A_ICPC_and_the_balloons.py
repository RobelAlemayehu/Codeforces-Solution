t = int(input())


for _ in range(t):
    n = int(input())
    p = input().strip()

    different = []

    for j in range(n):
        if p[j] not in different:
            different.append(p[j])


    print(n + len(different))

    


