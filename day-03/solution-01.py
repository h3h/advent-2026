#!/usr/bin/env python3

import sys
from itertools import combinations
from typing import NamedTuple

DEBUG = "--debug" in sys.argv


class Tree(NamedTuple):
    x: int
    y: int


class Edge(NamedTuple):
    a: Tree
    b: Tree


def trees_from_input(input):
    return [
        [Tree(x, y) for y, char in enumerate(line.strip()) if char == "#"]
        for x, line in enumerate(list(input))
        if len(line.strip()) > 0
    ]


def sparse_transpose(matrix, width):
    """Transposes a matrix with ragged rows of Trees (sparse values) into ragged columns"""
    return [
        [tree for row in matrix for tree in row if tree.y == col]
        for col in range(width)
    ]


grid = None
grid_width = 0
filename = "input.txt"
if "--short" in sys.argv:
    filename = "input-short.txt"

with open(filename, "r", encoding="utf-8") as file:
    grid_width = len(file.readline().strip())
    file.seek(0)
    grid = trees_from_input(file)
    if DEBUG:
        for y, line in enumerate(grid):
            print(f"{y}: {line}")

edges_h = [Edge(a, b) for trees in grid for a, b in combinations(trees, 2)]
edges_v = [
    Edge(a, b)
    for trees in sparse_transpose(grid, grid_width)
    if len(trees) > 0
    for a, b in combinations(trees, 2)
    if a.y == b.y
]

print("horizontal:")
for edge in edges_h:
    print(f"{edge}")

print("vertical:")
for edge in edges_v:
    print(f"{edge}")

#   ## trees -> edges
#
#   case 1: top left corner
#     top_left = Point(row, col)
#
#   case 2: top right corner
#     record the edge
#     edges_h[row] = (top_left, Point(row, col))
#
#   case 3: bottom left corner
#     edges_v[col] = (top_left, Point(row, col))
#
#   case 4: bottom right corner
#     edges_h[row] = (bottom_left, Point(row, col))
#
#
#   ## edges -> squares
#
#   # for each horizontal edge found
#   for (point_left, point_right) in edges_h:
#
#     # look for a vertical edge beginning in the same column
#     for (point_top, point_bot) in edges_v[point_left.x]:
#
#
#
#     if top_right
