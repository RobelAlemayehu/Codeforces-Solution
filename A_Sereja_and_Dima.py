n = int(input())

cards = list(map(int, input().split()))

sereja = 0
dima = 0
cards.sort(reverse=True)
 
for i in range(n):
    if i % 2 == 0 or i == 0:
        sereja += cards[i]
    else:
        dima += cards[i]

print(sereja, dima)