t = int(input())



for _ in range(t):
    n = int(input())
    nums = list(map(int, input().split()))
    nums.sort()

    p = True 
    for i in range(1, n):
        if nums[i] -  nums[i -1] > 1:
            p = False
            break
    
    if p:
        print("YES")
    else:
        print("NO")
