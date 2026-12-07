#!/usr/bin/env python3

# https://adventofcode.com/2017/day/1 - "Inverse Captcha"
# Author: Greg Hamerly

import sys

def solve(line, offset):
    ans = 0
    for i in range(len(line)):
        if line[i] == line[(i + offset) % len(line)]:
            ans += int(line[i])
    return ans

def part1(data):
    return solve(data[0], 1)

def part2(data):
    return solve(data[0], len(data[0]) // 2)

def mogrify(line):
    return line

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
