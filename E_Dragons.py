s, n = map(int, input().split())

dragon = []

for _ in range(n):
    x, y = map(int, input().split())
    dragon.append((x,y))


dragon.sort()

for x, y in dragon:
    if s > x:
        s += y
    else:
        print("NO")
        break
else:
    print("YES")