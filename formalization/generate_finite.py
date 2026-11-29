"""Render the signed symbol rows in witnesses.json as row-major bit planes."""
from pathlib import Path
import argparse, json

def planes(table,n):
    result=[[0,0] for _ in range(n)]
    assert len(table)==n
    for i,row in enumerate(table):
        cells=row.split()
        assert len(cells)==n
        for j,cell in enumerate(cells):
            used=set()
            for token in cell.split(','):
                k=int(token)
                assert 1 <= abs(k) <= n and abs(k) not in used
                used.add(abs(k))
                result[abs(k)-1][k<0] |= 1 << (i*n+j)
    return '[' + ',\n  '.join(f'({a}, {b})' for a,b in result) + ']'

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('witnesses',type=Path)
parser.add_argument('output',type=Path)
args=parser.parse_args()
src=Path(__file__).with_name('FiniteChecker.template').read_text()
data=json.loads(args.witnesses.read_text())
assert sorted(map(int,data))==[8,9,10,12,13,14]
for n in sorted(map(int,data)):
    a,b=data[str(n)]
    src+=f'\ndef a{n} : Cube := {planes(a,n)}\n\ndef b{n} : Cube := {planes(b,n)}\n'
    src+=f'\ntheorem certificate{n} : validPair {n} a{n} b{n} = true := by decide +kernel\n#print axioms certificate{n}\n'
args.output.write_text(src+'\nend ItalianFinite\n')
