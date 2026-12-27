"""Rebuild G179b from the genus-five input and apply the stated conditional deletions."""
from collections import Counter
from dual13 import cases, prev, details

old = []
left = []
used = Counter()
degree_counts = Counter()
for k, row in enumerate(sorted(prev.coarse(5)), 1):
    p,q,h,m,H = row[:5]
    for z,s,g,K in details(5,row):
        if K:
            continue
        a = tuple(c[2] for _,_,c in z)
        if k in (21,55,112,115,120,121,122,123,125,126,128,129,130):
            continue
        if k == 53 and len(z) == 1:
            continue
        old.append(k)
        assert s == 1 and g == 0
        assert all(c[1] == 1 for _,_,c in z)
        degree_counts[len(a)] += 1
        if k in (4,12,39,53):
            assert len(a)==2
            used[{4:"G184", 12:"G184", 39:"G182", 53:"G181"}[k]] += 1
        elif len(a)==2 and (k,a[0]) in cases:
            assert cases[k,a[0]][0] == a[1]
            used["G185"] += 1
        elif k == 23 and a == (10,):
            used["G186-188"] += 1
        elif k == 16 and a in ((1,7),(5,3)):
            used["G189"] += 1
        else:
            assert all(c[0] == 1 for _,_,c in z)
            assert p == q+1 and q in (2,3) and 6 <= m <= 12 and 4 <= h <= 9
            if h <= 5:
                assert len(a)==1 and k in (29,34,37)
            left.append((k,a))
            print(k,(p,q,h,m,H),a,[(u,v) for u,v,_ in z])

assert Counter(old) == {1:4,4:1,7:3,9:8,12:1,13:4,16:7,23:4,
                        29:2,34:3,37:2,39:1,53:1}
assert degree_counts == {1:7,2:24,3:10}
assert used == {"G181":1,"G182":1,"G184":2,"G185":14,"G186-188":1,"G189":2}
by_row = dict(sorted(Counter(k for k,a in left).items()))
by_size = dict(sorted(Counter(len(a) for k,a in left).items()))
assert by_size == {1:6,2:4,3:10}
assert len(left)==len(set(left))==20
print("G179b",len(old),"allocated by size",dict(degree_counts))
print("conditional exclusions",dict(sorted(used.items())))
print("remaining",len(left),"row counts",by_row,"size counts",by_size)
