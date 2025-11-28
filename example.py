step = 2
i = 0
empty = []
while i < 10:
    i += step
    empty.append(i)
for i in empty:
    for c in range(0, 20, i):
        print(c)

