"""Read typeset-appendix letter tables and verify both signed arrays in each order."""
from argparse import ArgumentParser
from itertools import product
from pathlib import Path
import json
import re


def require(condition, message):
    if not condition:
        raise ValueError(message)


def decode(text, n):
    rows = [row.split() for row in text.splitlines() if row.strip()]
    require(len(rows) == n and all(len(row) == n for row in rows), 'board dimensions')
    cube = [[[0 for j in range(n)] for i in range(n)] for k in range(n)]
    for i,row in enumerate(rows):
        for j,cell in enumerate(row):
            for ch in cell:
                k = ord(ch.lower()) - ord('a')
                require(ch.isascii() and ch.isalpha() and 0 <= k < n, 'symbol range')
                require(cube[k][i][j] == 0, 'duplicate symbol')
                cube[k][i][j] = 1 if ch.islower() else -1
    return cube


def alternating(line):
    signs = [x for x in line if x != 0]
    return bool(signs) and len(signs) % 2 == 1 and all(s == (-1)**k for k,s in enumerate(signs))


def verify(n, cubes):
    require(len(cubes)==2, 'two cubes required')
    negatives = []
    for x in cubes:
        for i,j in product(range(n),repeat=2):
            require(alternating(x[i][j]), 'row alternation')
            require(alternating([x[i][k][j] for k in range(n)]), 'column alternation')
            require(alternating([x[k][i][j] for k in range(n)]), 'symbol alternation')
        num = sum(v < 0 for layer in x for row in layer for v in row)
        require(num > 0, 'at least one negative entry per cube')
        negatives.append(num)
    for p,q in product(cubes[0],cubes[1]):
        require(sum(x*y for row,s in zip(p,q) for x,y in zip(row,s)) == 1, 'orthogonality')
    return dict(n=n, negatives=negatives, lines=6*n*n, plane_products=n*n)


def read_appendix(text):
    sections = re.split(r'^#### Order (\d+)\s*$', text, flags=re.MULTILINE)[1:]
    pairs={}
    for size,section in zip(sections[::2],sections[1::2]):
        n=int(size)
        require(n not in pairs,'repeated order')
        pairs[n]=[decode(table,n) for table in re.findall(r'```text\s*\n(.*?)\n```',section,re.S)]
    require(set(pairs) == {8,9,10,12,13,14},'wrong finite orders')
    return pairs


if __name__ == '__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('proof',type=Path)
    args=parser.parse_args()
    pairs=read_appendix(args.proof.read_text())
    print(json.dumps([verify(n,cubes) for n,cubes in sorted(pairs.items())],indent=2))
    bad=pairs[8]
    bad[0][0][0][0] = 1 if bad[0][0][0][0] == 0 else 0
    try:
        verify(8,bad)
    except ValueError:
        print('Deliberately changed coefficient rejected.')
    else:
        raise ValueError('Failure to reject corruption')
