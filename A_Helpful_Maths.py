s = list(input())

separated = []

for ch in s:
    if ch != '+':
        separated.append(ch)

changed = sorted(separated)

result = "+".join(changed)

print(result)

  