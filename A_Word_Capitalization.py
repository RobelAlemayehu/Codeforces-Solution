words = str(input())

result = ""
first_car = words[0].upper()
result += first_car

for i in range(1,len(words)):
    result += words[i]


print(result)