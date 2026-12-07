#!/usr/bin/env python3

# https://adventofcode.com/2017/day/2 - "Corruption Checksum"
# Author: Greg Hamerly

import sys

def part1(data):
    ans = 0
    for line in data:
        ans += line[-1] - line[0]
    return ans

def part2(data):
    ans = 0
    for line in data:
        done = False
        for i, a in enumerate(line):
            for b in line[i+1:]:
                if b % a == 0:
                    ans += b // a
                    done = True
                    break
            if done:
                break
    return ans

def mogrify(line):
    return sorted(map(int, line.split()))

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
