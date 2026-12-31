import json, math, hashlib, re
from pathlib import Path
from fractions import Fraction
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Run with assertions enabled (omit -O).")

root = Path(__file__).resolve().parent
manifest = (root/'SHA256SUMS').read_text().splitlines()
for line in manifest:
    digest, filename = line.split()
    assert hashlib.sha256((root/filename).read_bytes()).hexdigest() == digest
print('SHA OK',len(manifest))
best = {}
for path in (root / 'schemes').glob('*.json'):
    match = re.fullmatch(r'([0-9x]+)_m([0-9]+)_(ZT|Q|Z)',path.stem)
    if match:
        fmt, rank, ring = match.groups()
        assert fmt not in best
        best[fmt] = (int(rank), ring, path)
assert len(best) == len(manifest) == 28
assert {root / line.split()[1] for line in manifest} == {item[2] for item in best.values()}


@lru_cache(None)
def rational(x):
    return Fraction(x)


def check(fmt,rank,ring,path):
    data = json.loads(path.read_text())
    n,m,p = map(int,fmt.split('x'))
    assert [n,m,p]==data['dimension'] and rank==data['rank'] and ring==data['ring']
    D = data['denominator']
    denoms = set()
    def sparse(row):
        result = []
        for i,x in enumerate(row):
            assert type(x)==int or (ring=='Q' and type(x)==str)
            if x:
                f = rational(x)
                denoms.add(f.denominator)
                assert D%f.denominator==0
                if ring=='ZT':
                    assert abs(f)==1
                result.append((i,f.numerator*(D//f.denominator)))
        assert result
        return result
    matrices = []
    bound = rank
    for key,size in zip('uvw',(n*m,m*p,p*n)):
        assert len(data[key])==rank and all(len(row)==size for row in data[key])
        rows = [sparse(row) for row in data.pop(key)]
        bound *= max(abs(x) for row in rows for i,x in row)
        matrices.append(rows)
    assert math.lcm(*denoms)==D
    # Every coefficient of the difference has magnitude strictly below the base.
    bits = (bound+D**3).bit_length()
    totals = [[0]*(m*p) for _ in range(n*m)]
    for u,v,w in zip(*matrices):
        packed = sum(z << (bits*k) for k,z in w)
        for a,x in u:
            row = totals[a]
            factor = x*packed
            for b,y in v:
                row[b] += factor*y
    for a,row in enumerate(totals):
        i,j = divmod(a,m)
        for b,value in enumerate(row):
            h,k = divmod(b,p)
            assert value == (D**3 << (bits*(k*n+i)) if j==h else 0), (fmt,a,b)
    print(fmt,rank,ring,D,'OK')
    return (n*m*p)**2


count = mac = 0
for fmt,args in best.items():
    equations = check(fmt,*args)
    count += equations
    mac += equations*args[0]
assert count == 517894180
print(f"Verified {len(best)} schemes and {count:,} tensor entries ({mac:,} dense terms).")
