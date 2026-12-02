from itertools import product, chain, pairwise

d = list(range(1,7))
distance = dict(zip(
    (pair for pair in product('roygbv', repeat=2)), 
    chain.from_iterable((d[-i:]+d[:-i] for i in range(1,7)))
))

program = open('input.txt', 'r').readline()[:-1]
print(sum(
        (distance[pair] for pair in pairwise(f'r{program}'))
    ))
