#!/usr/bin/env python3

# https://adventofcode.com/2017/day/3 - "Spiral Memory"
# Author: Greg Hamerly

import sys

def part1(data):
    n = data[0]

    # the largest value in each ring increases as (2n+1)^2: 1, 9, 25, 49, 81, 121, etc.
    ring = 0
    while (2 * ring + 1) ** 2 < n:
        ring += 1

    # there are 8n numbers in ring n
    # and the 4 corners are at
    #   - c1 = (2 * ring + 1) ** 2
    #   - c2 = (2 * ring + 1) ** 2 - 2 * ring
    #   - c3 = (2 * ring + 1) ** 2 - 4 * ring
    #   - c4 = (2 * ring + 1) ** 2 - 6 * ring
    # and the 4 midpoints are at
    #   - m1 = (c1 + c2) / 2
    #   - m2 = (c2 + c3) / 2
    #   - m3 = (c3 + c4) / 2
    #   - m4 = c4 - ring
    ring_index = (2 * ring + 1) ** 2 - n

    # figure out the numbers representing the corners
    c1 = (2 * ring + 1) ** 2
    c2 = c1 - 2 * ring
    c3 = c2 - 2 * ring
    c4 = c3 - 2 * ring

    # figure out the numbers representing the midpoints between corners
    m1 = (c1 + c2) // 2
    m2 = (c2 + c3) // 2
    m3 = (c3 + c4) // 2
    m4 = c4 - ring

    f = lambda x: abs(n - x)
    ans = ring + min(map(f, [m1, m2, m3, m4]))

    return ans

def encode(n):
    # turn an integer in the spiral into a pair of coordinates (row, column)
    if n == 1:
        return (0, 0)

    ring = 0
    while (2 * ring + 1) ** 2 < n:
        ring += 1

    row = col = ring # the bottom right of each ring is at (ring, ring)

    # we move in these directions for 2*ring moves each, 8*n moves per ring
    dirs = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    # count backwards from the bottom right corner until we reach n
    j = 0
    for i in range((2 * ring + 1) ** 2, n, -1): 
        dr, dc = dirs[j // (2 * ring)]
        row += dr
        col += dc
        j += 1

    return row, col

def part2(data):
    n = data[0]

    # values stored as we walk through the spiral; location -> stored value
    storage = {encode(1): 1}

    i = 2
    while max(storage.values()) <= n:
        r, c = encode(i)
        a = 0
        for rr in [r-1, r, r+1]:
            for cc in [c-1, c, c+1]:
                a += storage.get((rr, cc), 0)
        storage[(r, c)] = a
        i += 1

    return max(storage.values())

def mogrify(line):
    return int(line)

def main():
    regular_input = __file__.split('/')[-1][:-len('.py')] + '.in'
    file = regular_input if len(sys.argv) <= 1 else sys.argv[1]
    print(f'using input: {file}')
    with open(file) as f:
        lines = [line.rstrip('\n') for line in f]

    data = list(map(mogrify, lines))

    print('part 1:', part1(data))
    print('part 2:', part2(data))

if __name__ == '__main__':
    main()
