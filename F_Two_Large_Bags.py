t= int(input())

def solve():
    n = int(input())
    nums = list(map(int, input().split()))
    
    counts = [0] * (max(nums) + 2)
    for num in nums:
        counts[num] += 1
    
    for i in range(len(counts)-1 - 1):
        if counts[i] == 0:
            continue
        if counts[i] == 1:
            print("NO")
            return
        after_use = counts[i] - 2
        counts[i + 1] += after_use
        
        
    if counts[-1] % 2 == 0:
        print("YES")
    else:
        print("NO")
for _ in range(t):
    solve()
