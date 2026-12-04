test_cases=[
    '''#...#
.....
.....
.....
#...#''',

'''.#..#
.....
.....
.#..#
.....''',

'''.....
.....
.##..
.##..
.....''',

'''#.###
.##.#
##.##
.#.#.
.##.#''',

'''#..#
.##.
.##.
#..#''',

'''#...#
.....
..#.#
.....
#.#.#''',

'''#...#..
.......
..#...#
.......
#...#..
.......
..#...#''',

'''.##..
.##.#
.....
#.##.
..##.''',

'''#.#.#
.....
#.#.#
.....
#.#.#
'''
]

def num_squares(area):
    tb = area.split('\n')
    count = 0
    for line_no, line in enumerate(tb):
        for pos, c1 in enumerate(line):
            if c1 == '#':
                for width, c2 in enumerate(line[pos+1:]):
                    if c2 == '#':
                        for height, bottom_line in enumerate(tb[line_no+1:]):
                            if bottom_line[pos] == bottom_line[pos+width+1] == '#':
                                count += 1
    return count

for test in test_cases:
    print(num_squares(test))