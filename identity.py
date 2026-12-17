"""Check the entire ten-vector identity in free projection words, modulo adjoint."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
if not __debug__:raise ValueError("enable assertions")

class Poly(dict):
    def __add__(a,b):
        c=defaultdict(int,a)
        for w,k in b.items():c[w]+=k
        return Poly({w:k for w,k in c.items() if k})
    def __neg__(a):return Poly({w:-k for w,k in a.items()})
    def __sub__(a,b):return a+(-b)
    def __mul__(a,b):
        c=defaultdict(int)
        for x,j in a.items():
            for y,k in b.items():
                if x and y:
                    if (x[-1]-y[0])%5 in (2,3):continue
                    if x[-1]==y[0]:
                        c[x+y[1:]]+=k*j
                        continue
                c[x+y]+=k*j
        return Poly({w:k for w,k in c.items() if k})
    def adj(a):return Poly({w[::-1]:k for w,k in a.items()})
    def sym(a):return a+a.adj()

def A(i):return Poly({(i%5,):1})
I=Poly({():1})
S=sum((A(i) for i in range(5)),Poly())
D=S-I-I
Z=S*S-S
def term(j):
    s=1 if j%2==0 else -1
    i=j if s==1 else j+1
    x=A(i)*A(i+s)
    v=A(i-s)*x
    r=(I-A(i-1)-A(i+1))*x
    assert x-A(i+s)*x==r+v
    assert not r.adj()*v
    assert x-A(i+s)*x==(A(i)*A(i+s)-A(i+s)*A(i))*A(i+s)
    assert v==(A(i-s)*A(i)-A(i)*A(i-s))*A(i+s)
    return r,v
def r(j):return term(j%10)[0]
def p(j):return term(j%10)[1]

def rhs(delta=2,offset=3):
    q=Poly()
    for j in range(10):
        q-=r(j).adj()*r(j)+(r(j).adj()*r(j+1)).sym()
        q-=((r(j)+p(j)).adj()*r(j+(delta if j%2==0 else -delta))).sym()
        q+=(p(j).adj()*p(j+(offset if j%2 else 1))).sym()
    return q
assert Z*D*Z==rhs()
assert Z*D*Z!=rhs(-2)
assert Z*D*Z!=rhs(2,-3)
def comm(j):
    return A(j)*A(j+1)-A(j+1)*A(j)
for i in range(5):
    assert comm(i)*comm(i+2)==A(i)*A(i+1)*A(i+2)*A(i+3)
for i in range(0,10,2):
    # even j and following odd k; each opposite budget gives a crossing.
    for j,k in [(i-1,i+1),(i,i+2),(i+1,i+4)]:
        assert (2*j-2*k)%5 in (1,4)
print('full operator identity, 5 products and two wrong orientations checked')

# Independent check by forming the quadratic polynomial on each orthant.
# If coordinates j,j+1 have opposite signs, subtracting m changes
# the quadratic by 2*m*dot(C@direction,x') with zero quadratic cost.
for s in product([1,-1],repeat=10):
    def twice(i,j):
        step=(i-j)%10
        if step==0:return 2
        if step in (1,9):return 2
        if step in (2,8):return 1+s[i]*s[j]
        return 0
    for i in range(10):
        j=(i+1)%10
        if s[i]==s[j]:continue
        d=[s[i]*twice(k,i)+s[j]*twice(k,j) for k in range(10)]
        assert d[i]==d[j]==0 and all(x*y>=0 for x,y in zip(d,s))
print('all 1024 cycle orthants passed')
