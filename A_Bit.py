
n = int(input())

operations = list(input())

result  = 0


for i in range(n):
    if operations[i] == "++X":
        result += 1
    elif operations[i] == "--X":
        result -= 1


print(operations)



