"""Day 06 https://adventofcode.com/2026/day/6"""
import readfile
import networkx as nx


def centerofgraph(edges):
    mygraph = nx.Graph()
    for edge in edges:
        node, neighbors = edge.split("-")
        neighbors = neighbors.split(",")
        for neighbor in neighbors:
            mygraph.add_edge(int(node), int(neighbor))
    centers = list(nx.center(mygraph))

    if len(centers) == 1:
        return centers[0]
    else:
        return nx.center(mygraph)


def solve_day06_part1():
    """
    Day 06 solver for part 1
    """
    edges = [
        "7-8",
        "6-9,8",
        "1-4,6",
        "5-7,6,2",
        "9-2,4",
        "3-1",
        "8-3"
    ]

    graphtest = centerofgraph(edges)
    assert graphtest == 6

    reading = readfile.Readfile('06')
    lines = reading.readfile()
    result_part1 = centerofgraph(lines)

    # Output solutions for part 1
    print("Day 6 part 1 : ", result_part1)


if __name__ == '__main__':
    solve_day06_part1()
