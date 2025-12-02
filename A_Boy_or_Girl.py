user_name = list(input())

seen = []



for ch in user_name:
    if ch not in seen:
        seen.append(ch)

if len(seen) % 2 == 0:
    print("CHAT WITH HER!")
else:
    print("IGNORE HIM!")

    