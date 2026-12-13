"""Minimum spanning tree solver (Kruskal + union-find).

Revision note: exact integer arithmetic throughout, so totals past
2**63 stay correct; disconnected graphs report -1, never a partial sum.

Reads one undirected weighted graph and writes the total weight of its
minimum spanning tree, or -1 when the graph is not connected.

Grading interface (program/v1): the graph is read from the single file in
/input (named <id>.in) and the answer is written to /output/<id>.out.
When /input is absent (local use), the graph is read from standard input
and the answer is printed to standard output.

Input format: first line n m (vertex count, edge count), then m lines
"u v w" with 0-based endpoints and an integer weight 0 <= w < 2**62.
Loops and repeated edges may occur; n is at least 1; a one-vertex graph
is connected and its answer is 0.

Speed notes: the whole input is parsed in one C-level pass
(bytes.split + map(int, ...)), edges are sorted once as (weight, u, v)
tuples, and union-find uses iterative path halving with union by size
and an early stop once n - 1 tree edges are taken, so the work after
parsing is O(m log m) with small constants.
"""

import os
import sys


def read_numbers():
    """Return the input integers, from /input/<id>.in or stdin."""
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    in_files = sorted(name for name in names if name.endswith(".in"))
    if in_files:
        path = os.path.join("/input", in_files[0])
        with open(path, "rb") as handle:
            return list(map(int, handle.read().split())), in_files[0][:-3]
    return list(map(int, sys.stdin.buffer.read().split())), None


def solve(numbers):
    """Return the MST total weight, or -1 if the graph is disconnected."""
    if not numbers:
        return -1
    n = numbers[0]
    if n <= 1:
        return 0
    m = numbers[1] if len(numbers) > 1 else 0
    count = (len(numbers) - 2) // 3
    if m > count:
        m = count
    nums = numbers
    edges = [(nums[i + 2], nums[i], nums[i + 1])
             for i in range(2, 2 + 3 * m, 3)]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    numbers, case_id = read_numbers()
    answer = solve(numbers)
    if case_id is not None:
        os.makedirs("/output", exist_ok=True)
        out_path = os.path.join("/output", case_id + ".out")
        with open(out_path, "w") as handle:
            handle.write(str(answer) + "\n")
    else:
        sys.stdout.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
