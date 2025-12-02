n = int(input())
count = 0

for _ in range(n):
    line = input().split()

    a = int(line[0])
    b = int(line[1])
    c = int(line[2])

    if a + b + c >= 2:
        count += 1


print(count)