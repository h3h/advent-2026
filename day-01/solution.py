#!/usr/bin/env python3

import math

def main(*argv):
    with open("input.txt") as f:
        inputs = [int(line.strip()) for line in list(f) if len(line.strip()) > 0]
        frequencies = {}
        for i in inputs:
            frequencies[i] = frequencies.setdefault(i, 0) + 1
        sorted_nums = sorted(frequencies.items(), key=lambda item: -item[1])
        print(f"top three: {math.prod([d[0] for d in sorted_nums[0:3]])}")  
        print(f"bottom three: {math.prod([d[0] for d in sorted_nums[-3:]])}")  

if __name__ == "__main__":
    main()

