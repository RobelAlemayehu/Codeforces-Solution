n, m = map(int, input().split())
nums1 = input()
nums2 = input()

a = list(map(int, nums1.split()))
b = list(map(int, nums2.split()))

final = []

i = 0
j = 0

while i < n and j < m:
    if a[i] < b[j]:
        final.append(a[i])
        i += 1
    else:
        final.append(b[j])
        j += 1


while i < n:
    final.append(a[i])
    i += 1

while j < m:
    final.append(b[j])
    j += 1

print(*final)


            
