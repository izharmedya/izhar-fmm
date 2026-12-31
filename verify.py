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
schemes = {}
for path in (root / 'schemes').glob('*.json'):
    match = re.fullmatch(r'([0-9x]+)_m([0-9]+)_(ZT|Q|Z)',path.stem)
    if match:
        fmt, rank, ring = match.groups()
        assert (fmt,ring) not in schemes
        schemes[fmt,ring] = (int(rank), ring, path)
assert len(schemes) == len(manifest) == 50
assert {root / line.split()[1] for line in manifest} == {item[2] for item in schemes.values()}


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
for (fmt,_),args in schemes.items():
    equations = check(fmt,*args)
    count += equations
    mac += equations*args[0]
assert count == 543828655
print(f"Verified {len(schemes)} schemes and {count:,} tensor entries ({mac:,} dense terms).")

# Paprzycki's 5x7-ZT residue costs, cyclic_families/residues.csv at b737de4b.
# External blocks are cited inputs. Only the local tensors are checked above.
costs = [0, 35, 55, 79, 104, 127, 158, 176, 206, 231, 254, 280, 303, 333, 346, 381, 401, 425, 450, 473, 500, 522, 546, 568, 582, 616, 637, 661, 684, 705, 726, 749, 772, 795, 806, 841, 861, 885, 910, 933, 960, 982, 1004, 1026, 1044, 1063, 1078, 1093]
new = 0
for (fmt, ring), (rank, _, path) in schemes.items():
    if fmt.startswith("5x7x") and path.name != "5x7x28_m680_ZT.json":
        k = int(fmt.split("x")[-1])
        assert ring in ("ZT", "Z") and rank < costs[k]
        costs[k] = rank
        new += 1
assert new == 22
excess = [cost - 23*k for k, cost in enumerate(costs)]
assert (max(excess[::2]), max(excess[1::2])) == (34, 36)
print("Checked 48 residue costs. Maximum excess over 23k is 34 (even), 36 (odd).")
