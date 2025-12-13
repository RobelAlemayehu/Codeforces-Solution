n = int(input())

cards = list(map(int, input().split()))

l, r = 0, n - 1
sereja = 0
dima = 0
turn = 0


while l <= r:
    if cards[l] > cards[r]:
        chosen = cards[l]
        l += 1
    else:
        chosen = cards[r]
        r -= 1


    if turn == 0:
        sereja += chosen
    else:
        dima += chosen
    
    turn ^= 1


print(sereja, dima)