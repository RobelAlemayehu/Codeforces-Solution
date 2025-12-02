n, k  = map(int, input().split())
list_of_numbers = list(map(int,input().split()))


count = 0


for i in range(n):
    if list_of_numbers[i] >= list_of_numbers[k - 1] and list_of_numbers[i] > 0:
        count += 1

print(count)