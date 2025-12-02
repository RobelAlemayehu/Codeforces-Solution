word1 = input().strip().lower()
word2 = input().strip().lower()

if word1 == word2:
    print(0)
elif word1 < word2:
    print(-1)
else:
    print(1)

    