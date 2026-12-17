"""Exact comparison audit. No numerical eigensolvers."""
import sympy as S
from itertools import product
if not __debug__:raise ValueError('enable assertions')
b,t,a,c=S.symbols('b t a c')
l=1+t
s=b**2
D=(1-s)*(l*l-s)
I=S.eye(2)
J=S.Matrix([[0,b],[b,0]])
X=S.diag(a,c)
Kp=I-X*(I+J).inv()*X
Kn=l*l*I-l*X*(l*I-J).inv()*X
K=S.Matrix([[t*(D+s*a*a),-b*a*c*(l-s)],[-b*a*c*(l-s),t*(D+s*c*c)]])
assert all(S.cancel(x)==0 for x in (Kn-Kp)*D/(l+1)-K)
assert S.expand(K.det()-(t*(D+b*b*a*c))**2+(b*a*c*(l-s))**2-t*t*D*s*(a-c)**2)==0
m=S.symbols('m')
assert S.expand(t*(D+b*m)-m*(l-s)-(1-b)*(l+b)*(t*(1-b*b+(1+b)*t)-m))==0
assert S.expand((1-b*b)*(1+b)-1-b*(1-b-b*b))==0
assert S.expand(c*c*(1-c*c)-b*b*(1-b*b)-(c*c-b*b)*(1-c*c-b*b))==0
print("direct 2x2 Schur pivots, determinant, threshold and endpoint scores")

r=(S.sqrt(5)-1)/2
W=S.Matrix([[1,r,0,0,r],[0,0,r,1,r],[0,S.sqrt(r),S.sqrt(r),0,-r*S.sqrt(r)]])
G=S.simplify(W.T*W)
assert G==S.Matrix(5,5,lambda i,j: 1 if i==j else r if (i-j)%5 in {1,4} else 0)
wrong=W.copy()
wrong[1,2]=0
assert S.simplify(wrong.T*wrong)[2,2]!=1
assert S.simplify(r*r*(1-r*r)+2-S.sqrt(5))==0
print("symmetric reducing sector")
for n in range(1,7):
    profiles=[]
    for k in product(range(1,n+1),repeat=5):
        if any(k[i]+k[i-1]+k[i-2]>n for i in range(5)):continue
        if not any(k[i]==k[i-2]==1 for i in range(5)):profiles.append(k)
    assert not profiles or n==6
    print(n,len(profiles),"positive rank patterns obeying triples with no ray chord")
