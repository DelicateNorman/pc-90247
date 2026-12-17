"""Rational checks for the dimension estimate. Python standard library."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import prod
if not __debug__:raise ValueError("enable assertions")

def vertex(rows):
    A=[list(map(Q,r)) for r in rows]
    for j in range(5):
        i=next((i for i in range(j,5) if A[i][j]),None)
        if i is None:return
        A[i],A[j]=A[j],A[i]
        A[j]=[x/A[j][j] for x in A[j]]
        for i in range(5):
            if i!=j:A[i]=[a-A[i][j]*b for a,b in zip(A[i],A[j])]
    return tuple(row[-1] for row in A)

# All defining hyperplanes, solved independently of the odd-cycle argument.
rows=[[int(i==j) for j in range(5)]+[b] for i in range(5) for b in (0,1)]
rows+=[[int((j-i)%5 in (0,2)) for j in range(5)]+[1] for i in range(5)]
pts=set()
for sub in combinations(rows,5):
    p=vertex(sub)
    if p and all(0<=p[i]<=1 and p[i]+p[i-2]>=1 for i in range(5)):pts.add(p)
assert len(pts)==12
bounds={}
for u,t2,a,h in [(0,Q(1,4),'0.7071','1.208'),(1,Q(16,81),'0.8538','0.404'),
                  (Q(1,2),Q(2,9),'0.8164','0.557')]:
    a,h=Q(a),Q(h)
    assert (2*a*a-1<0 or (2*a*a-1)**2<1-4*t2)
    assert (1-a*a)*(1+a)<2*h*a**3
    bounds[u]=h

U=max(prod(bounds[z] for z in p) for p in pts)
assert U<Q(1,10)
assert 2*Q('1.21')**4<5
assert (2+Q(2,9)*Q('1.06787183'))**2>5
assert 5*(1+Q('.7071'))/2>4 and 2*Q('.7071')**2<1
print('vertices',len(pts),'product bound',U,float(U))
# Test finite tail formula against backwards max recurrence with two boundary
# conditions. Include zeros, large factors together and on different sides.
for b in product([Q(0),Q(1,4),Q(6,5)],repeat=5):
    if prod(b)>=Q(1,10):continue
    n=10
    H=[[2*max(prod(b[(i+r)%5] for r in range(z)) for z in range(n-j,n-j+5))
        for j in range(n+1)] for i in range(5)]
    for i in range(5):
        assert H[i]==sorted(H[i]) and H[i][-1]>=2 and H[i][0]<Q(5,100)
        for j in range(n):
            assert H[i][j]==b[i]*H[i-4][j+1]
        d=Q(2)
        for j in reversed(range(n,n+55)):d=max(2,b[(i+j)%5]*d)
        assert H[i][-1]==d
print('tail products, floors, cyclic direction and zero weights checked')
