q = int(input())


for _ in range(q):
    n = int(input())

    s, t = map(str, input().split())
    
    if sorted(s) == sorted(t):
        print("YES")
    else:
        print("NO") 

