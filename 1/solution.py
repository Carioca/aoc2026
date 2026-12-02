from math import prod
from collections import Counter

counts = Counter(
    (int(line) for line in open('input.txt', 'r'))
)
print(prod(
    (entry[0] for entry in counts.most_common(3))
))
print(prod(
    (entry[0] for entry in counts.most_common()[-3:])
))