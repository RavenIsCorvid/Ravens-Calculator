from collections import Counter

c = Counter()
c[1] += 1
c[2] += 5
c.pop(1)
print(c)