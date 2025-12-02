t = int(input())

for _ in range(t):
    n = int(input())
    s = input().strip()


    count_ = 0
    count = 0
    for i in range(n):
        if s[i] == "_":
            count_ += 1
        else:
            count += 1
    
    if count < 2 or count_ == 0:
        print(0)
        continue



    print((count// 2) * count_ * (count- (count //2)))
    

        