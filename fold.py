"""Exact algebra for folding and cancelling. Assertions required."""
from identity import A,S,I,Poly,r,p
import sympy as s
if not __debug__:raise ValueError('enable assertions')
# Use raw free words to check the entire relation prior to the eigenvector test.
O=sum((p(j).adj()*p(j+3) for j in range(1,10,2)),Poly())
E=sum((p(j).adj()*p(j+1) for j in range(0,10,2)),Poly())
C=sum((p(j).adj()*r(j+(2 if j%2==0 else -2)) for j in range(10)),Poly())
def path(n,step=1):
    result=Poly()
    for i in range(5):
        a=A(i)
        for j in range(n):a=a*A(i+step*(j+1))
        result+=a
    return result
assert O==path(4)
assert E==path(5,-1)
assert E.sym()-C==O.sym()*(S-I)
assert E.sym()+C!=O.sym()*(S-I)
assert E.sym()-C!=O.sym()*S
for k in range(0,10,2):
    u,w=p(k-2),p(k-3)
    assert A(k+2)*u==u and A(k-1)*w==w
    assert not u.adj()*w and not u.adj()*r(k+5) and not w.adj()*r(k)
print('path identity, two failed mutations and mixed orthogonality')

# Build the quadratic in ten independent indeterminates and compare coefficients.
x=s.symbols('x0:10')
J=s.ones(5)
H=s.Matrix(5,5,lambda i,j:-1 if (i-j)%5 in (1,4) else 1)
def vec(sign):
    return s.Matrix([(x[j]+sign*x[j+5]) if j%2==0 else
                     (x[j+5]+sign*x[j]) for j in range(5)])
Q=sum(x[i]*(x[i]+2*x[(i+1)%10]+2*x[(i+2)%10]) for i in range(10))

def form(R,u):return u.dot(R*u)
assert not s.expand(2*Q-form(J,vec(1))-form(H,vec(-1)))
assert s.expand(2*Q-form(H,vec(1))-form(J,vec(-1)))
# Use finite interpolation instead of symbolic determinant factorization.
# After scaling by xy, degree <=3 in x, <=2 in y by diagonal multilinearity.
k=s.sqrt(2)
for u in range(1,5):
    for v in range(1,4):
        A0=H+k*s.diag(s.Rational(1,u),s.Rational(1,v),u,u,v)
        refs=[v*(u+k),k*(u+v)+2,2*(u*u+u*v+k*u+1),
              2*u*u*(k*(u-v)+2),4*u*u*(v*(u-v)+k*v-1)]
        for j,z in enumerate(refs,1):
            assert s.expand(u*v*A0[:j,:j].det(method='berkowitz')-z)==0
print("ten-variable coefficients and all five leading minors")
