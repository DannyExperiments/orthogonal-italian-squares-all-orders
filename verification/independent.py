"""Run with python3 independent.py <witnesses.json>. Uses only the standard library."""

import json
import sys
from itertools import product
from pathlib import Path


class Invalid(ValueError):
    pass


def parse(rows, n):
    if len(rows) != n:
        raise Invalid("row count")
    cube = []
    for row in rows:
        cells = row.split()
        if len(cells) != n:
            raise Invalid("column count")
        decoded = []
        for cell in cells:
            vector = [0] * n
            previous = -1
            for signed in map(int, cell.split(",")):
                index = abs(signed) - 1
                if not 0 <= index < n or vector[index]:
                    raise Invalid("symbol outside alphabet or repeated")
                if index < previous:
                    raise Invalid("symbols out of order")
                previous = index
                vector[index] = 1 if signed > 0 else -1
            decoded.append(vector)
        cube.append(decoded)
    return cube


def line_check(values, direction):
    # Prefix sums of a signed alternating line are bits; its total is one.
    total = 0
    for value in values:
        total += value
        if total not in (0, 1):
            raise Invalid(direction)
    if total != 1:
        raise Invalid(direction)


def check_member(cube):
    n = len(cube)
    for a, b in product(range(n), repeat=2):
        line_check(cube[a][b], "vertical")
        line_check((cube[a][j][b] for j in range(n)), "horizontal row")
        line_check((cube[i][a][b] for i in range(n)), "horizontal column")
    count = sum(v.count(-1) for row in cube for v in row)
    if count == 0:
        raise Invalid("Latin member")
    return count


def verify(pair, n):
    if len(pair) != 2:
        raise Invalid("pair length")
    left, right = (parse(rows, n) for rows in pair)
    counts = (check_member(left), check_member(right))
    for a, b in product(range(n), repeat=2):
        value = sum(
            left[i][j][a] * right[i][j][b]
            for i, j in product(range(n), repeat=2)
        )
        if value != 1:
            raise Invalid("plane product")
    return counts


def must_reject(expected, func, *args):
    try:
        func(*args)
    except Invalid as exc:
        if str(exc) != expected:
            raise
    else:
        raise RuntimeError(f"unexpected acceptance: {expected}")


# Ernst et al., Theorem 7.7, first displayed pair, m = 5.
SEED = [
    ["1 3 4 2 5", "2 1 3 5 4", "3 2,-3,5 1 4 3", "4 3 2,-3,5 3 1", "5 4 3 1 2"],
    ["4 1 2 5 3", "3 2 4 1 5", "2 4 1,-2,3,-4,5 4 2", "1 5 2 3 4", "5 3 4 2 1"],
]


def filled_fifteen():
    result = []
    for seed, slope in zip(SEED, (1, 2)):
        rows = []
        for i in range(15):
            r, u = divmod(i, 5)
            cells = []
            for j in range(15):
                c, v = divmod(j, 5)
                if r == c == 0:
                    cells.append(seed[u].split()[v])
                else:
                    symbol = 5 * ((r + slope * c) % 3) + ((u + slope * v) % 5) + 1
                    cells.append(str(symbol))
            rows.append(" ".join(cells))
        result.append(rows)
    return result


def main():
    witnesses = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    if set(witnesses) != {"8", "9", "10", "12", "13", "14"}:
        raise Invalid("witness inventory")
    for n in sorted(map(int, witnesses)):
        counts = verify(witnesses[str(n)], n)
        print(f"n={n}: negatives={counts}, line checks={6*n*n}, products={n*n}")
    for n, pair in [(5, SEED), (15, filled_fifteen())]:
        print(f"constructed n={n}: negatives={verify(pair, n)}, products={n*n}")

    must_reject("plane product", verify, [SEED[0], SEED[0]], 5)
    ordinary = [" ".join(str(1 + (i+j) % 5) for j in range(5)) for i in range(5)]
    must_reject("Latin member", verify, [ordinary, SEED[1]], 5)
    damaged = parse(SEED[0], 5)
    damaged[2][1][2] = 1
    must_reject("vertical", line_check, damaged[2][1], "vertical")
    permuted = [SEED[0][i] for i in [0, 1, 3, 2, 4]]
    must_reject("horizontal column", check_member, parse(permuted, 5))
    transposed = [" ".join(cells) for cells in zip(*(row.split() for row in permuted))]
    must_reject("horizontal row", check_member, parse(transposed, 5))
    must_reject("symbol outside alphabet or repeated", parse, ["1,-1"], 1)
    must_reject("symbol outside alphabet or repeated", parse, ["2"], 1)
    must_reject("symbols out of order", parse, ["2,1 2", "2 1"], 2)
    print("8 negative controls rejected")


if __name__ == "__main__":
    main()
