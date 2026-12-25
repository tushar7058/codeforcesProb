t = int(input())
for _ in range(t):
    l, a, b = map(int, input().split())

    aubrey = set()
    sunny = set()

    pos = 0
    while pos not in aubrey:
        aubrey.add(pos)
        pos = (pos + a) % l

    pos = 0
    while pos not in sunny:
        sunny.add(pos)
        pos = (pos + b) % l

    common = aubrey & sunny

    print(len(common))



