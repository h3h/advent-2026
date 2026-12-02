#!/usr/bin/env python3

import math

def main(*argv):
    print("in main")
    with open("input.txt") as f:
        inputs = [int(line.strip()) for line in list(f) if len(line.strip()) > 0]
        frequencies = {}
        for i in inputs:
            frequencies[i] = frequencies.setdefault(i, 0) + 1
        sorted_nums = sorted(frequencies.items(), key=lambda item: -item[1])
        top_three = sorted_nums[0:3]
        print(top_three)
        print(f"multiple: {math.prod([d[0] for d in top_three])}")  

if __name__ == "__main__":
    main()

