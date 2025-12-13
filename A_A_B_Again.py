import utils.transport
import utils.session
t = int(input())

for _ in range(t):

    n = int(input())

    _sum = 0

    while n > 0:
        _sum += n % 10
        n //= 10

    print(_sum)

