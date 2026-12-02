import math, collections

counts = collections.Counter(
    (int(line) for line in open('input.txt', 'r'))
)
print(math.prod(
    (entry[0] for entry in counts.most_common(3))
))
print(math.prod(
    (entry[0] for entry in counts.most_common()[-3:])
))