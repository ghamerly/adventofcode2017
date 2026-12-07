#!/usr/bin/env python3

# https://adventofcode.com/2017/day/4 - "High-Entropy Passphrases"
# Author: Greg Hamerly

import sys

def solve(data, f):
    ans = 0
    for tokens in data:
        tokens = list(map(f, tokens))
        if len(tokens) == len(set(tokens)):
            ans += 1
    return ans

def part1(data):
    return solve(data, lambda s: s)

def part2(data):
    return solve(data, lambda s: ''.join(sorted(s)))

def mogrify(line):
    return line.split()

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
