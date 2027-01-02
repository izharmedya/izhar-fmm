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
        assert (fmt,ring,rank) not in schemes
        schemes[fmt,ring,rank] = (int(rank), ring, path)
assert len({fmt for fmt, _, _ in schemes}) == 116
assert len(schemes) == len(manifest) == 169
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
for (fmt,_,_),args in schemes.items():
    equations = check(fmt,*args)
    count += equations
    mac += equations*args[0]
assert count == 1085546417
print(f"Verified {len(schemes)} schemes and {count:,} tensor entries ({mac:,} dense terms).")

# Paprzycki's 5x7-ZT residue costs, cyclic_families/residues.csv at b737de4b.
# External blocks are cited inputs. Only the local tensors are checked above.
costs = [0, 35, 55, 79, 104, 127, 158, 176, 206, 231, 254, 280, 303, 333, 346, 381, 401, 425, 450, 473, 500, 522, 546, 568, 582, 616, 637, 661, 684, 705, 726, 749, 772, 795, 806, 841, 861, 885, 910, 933, 960, 982, 1004, 1026, 1044, 1063, 1078, 1093]
# Width 15 also admits the external 12 + 3 split documented in HISTORY.md.
costs[15] = min(costs[15], 298 + costs[3])
# Keep the historical v1.2 checks separate from the new files.
v13 = {11: 273, 16: 385, 18: 431, 20: 476, 22: 523, 23: 546, 24: 570, 26: 614, 28: 661, 32: 753, 34: 799, 36: 845, 38: 892, 40: 938, 41: 963, 42: 985, 43: 1008, 44: 1030, 45: 1055}
v13_keys = {(f'5x7x{k}', 'ZT', str(rank)) for k, rank in v13.items()}
assert v13_keys <= schemes.keys()
v14 = {16: 383, 18: 428, 20: 474, 22: 522, 23: 544, 24: 568, 28: 660, 34: 798, 36: 844, 40: 937, 42: 984, 44: 1029}
v14_keys = {(f'5x7x{k}', 'ZT', str(rank)) for k, rank in v14.items()}
assert v14_keys <= schemes.keys()
v15 = {8: 196, 9: 222, 10: 248, 11: 268, 12: 288, 13: 314, 14: 335, 16: 382, 27: 640, 31: 732, 34: 797, 35: 824, 37: 870, 39: 916}
v15_keys = {(f'5x7x{k}', 'ZT', str(rank)) for k, rank in v15.items()}
assert v15_keys <= schemes.keys()
legacy = {key: entry for key, entry in schemes.items() if key not in (v13_keys | v14_keys | v15_keys)}
assert len(legacy) == 124
widths = set()
for (fmt, _, _), (rank, ring, path) in legacy.items():
    if fmt.startswith("5x7x") and ring in ("ZT", "Z"):
        k = int(fmt.split("x")[-1])
        costs[k] = min(rank, costs[k])
        widths.add(k)
assert len(widths) == 24
assert {k: costs[k] for k in (27, 28, 35, 39, 41, 42)} == {
    27: 641, 28: 677, 35: 825, 39: 932, 41: 964, 42: 999
}
excess = [cost - 23*k for k, cost in enumerate(costs)]
assert (max(excess[::2]), max(excess[1::2])) == (33, 35)
print("Legacy integer construction, 48 residue costs. Maximum excess over 23k is 33 (even), 35 (odd).")


def verify_certificate(name, even, odd):
    folder = root / 'proofs' / name
    entries = {}
    for line in (folder / 'SHA256SUMS').read_text().splitlines():
        digest, filename = line.split()
        assert filename not in entries, filename
        path = folder / filename
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest, path
        entries[filename] = path

    files = {p for p in entries.values() if p.parent == folder / 'witnesses'}
    assert files == set((folder / 'witnesses').glob('*.json'))
    costs = {}
    for path in sorted(files):
        match = re.fullmatch(r'r(\d\d)_([0-9x]+)_m(\d+)_ZT', path.stem)
        assert match, path
        r, fmt, rank = match.groups()
        r, rank = int(r), int(rank)
        assert r not in costs and 1 <= r <= 48, path
        # Small widths are stored in canonical order (cyclic symmetry and transposition).
        assert fmt == 'x'.join(map(str, sorted((5, 7, r)))), path
        check(fmt, rank, 'ZT', path)
        assert rank <= 23*r + (odd if r % 2 else even), path
        costs[r] = rank
    assert set(costs) == set(range(1, 49))
    assert costs[48] == 23*48
    print(f'{name} OK: 48/48 exact witnesses, even +{even}, odd +{odd}')
    return costs


verify_certificate('mod48_zt24', 24, 24)
family = verify_certificate('mod48_zt20_22', 20, 22)
assert family[26] == 618
assert ('5x7x26', 'ZT', '618') in schemes
# Only use ternary schemes already checked above for the v1.2 refinement.
improved = set()
for (fmt, ring, _), (rank, _, _) in legacy.items():
    if ring == 'ZT' and fmt.startswith('5x7x'):
        r = int(fmt.split('x')[-1])
        if r in family and rank < family[r]:
            family[r] = rank
            improved.add(r)
assert improved == {27, 29, 31, 35, 37, 41}
overhead = {r: rank - 23*r for r, rank in family.items()}
assert sum(x <= 20 for x in overhead.values()) == 43
assert sum(x <= 21 for x in overhead.values()) == 46
assert {r for r, x in overhead.items() if x == 22} == {23, 43}
# Every width n = 48q + r, 1 <= r <= 48, uses q full blocks and witness r.
for r, rank in v13.items():
    assert rank < family[r]
    family[r] = rank
assert family[48] == 1104 and family[26] == 614
assert all(family[r] <= 23*r + 20 for r in range(1, 49))
assert sum(family[r] - rank for r, rank in v14.items()) == 18
for r, rank in v14.items():
    assert rank < family[r]
    family[r] = rank
for r, rank in v15.items():
    assert rank < family[r]
    family[r] = rank
table = (root / 'proofs' / 'uniform.md').read_text()
rows = re.findall(r'^\| (\d+) \| \[(\d+)\]\(\.\./([^)]+)\) \| (\d+) \|', table, re.M)
assert len(rows) == 48
for r, (width, rank, filename, extra) in enumerate(rows, 1):
    assert (int(width), int(rank), int(extra)) == (r, family[r], family[r] - 23*r)
    path = root / filename
    assert path.parent in (root / 'schemes', root / 'proofs/mod48_zt20_22/witnesses')
    data = json.loads(path.read_text())
    assert data['dimension'] == sorted([5, 7, r])
    assert data['rank'] == family[r] and data['ring'] == 'ZT'
print('5x7xn verified: 614 products at n=26, at most 23n + 20 for all n >= 1')
