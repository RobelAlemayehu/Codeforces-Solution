t = int(input())


for i in range(t):
    n = int(input())
    nums = list(map(int, input().split()))
    target = int(input())

    max_num = max(nums)
    min_nums = min(nums)

    if min_nums <= target <= max_num:
        print("YES")
    else:
        print("NO")



