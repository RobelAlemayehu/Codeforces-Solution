polyhydron = {
    "Tetrahedron": 4,
    "Cube": 6,
    "Octahedron": 8,
    "Dodecahedron": 12,
    "Icosahedron": 20
}

n = int(input())
_sum = 0
for _ in range(n):
    _sum += polyhydron[input().strip()]

print(_sum)
