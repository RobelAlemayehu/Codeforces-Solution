n = int(input())
a = list(map(int, input().split()))
m = int(input())
q = list(map(int, input().split()))


a.sort()
_sum = sum(a)
result = []

for qi in q:
    free = a[n - qi]
    result.append(_sum - free)
print("\n".join(map(str, result)))

