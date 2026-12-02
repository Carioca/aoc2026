from itertools import product, chain, pairwise

pairs = (pair for pair in product('roygbv', repeat=2))
d = list(range(1,7))
ds = chain.from_iterable((d[-i:]+d[:-i] for i in range(1,7)))

distance = dict(zip(pairs, ds))

def total(program):
    program = f'r{program}'
    return sum(
        (distance[pair] for pair in pairwise(program))
    )

program = open('input.txt', 'r').readline()[:-1]
print(total(program))
