t = int(input())

for _ in range(t):
    n = int(input()) # n is even 
    a = list(map(int, input().split()))

    a.sort()
    max_difference = 0

    for i in range(0, n, 2):
        diference = a[i + 1] - a[i]
        
        if diference > max_difference:
            max_difference = diference

    print(max_difference)


