"""Verify (8) directly in physical order on Ma's five published Table 2 inputs."""
from pathlib import Path
import ast,hashlib,sys
import sympy as S
if not __debug__:raise ValueError("enable assertions")
# Read the two integer literals; no import or execution of the source file.
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='e6b7659e7da46ccf0ae9a5df30313d1244e91b528262b10a3af253c0c0c5073c'
data={x.targets[0].id:ast.literal_eval(x.value) for x in ast.parse(src).body
      if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name)
      and x.targets[0].id in ('FRAMES','REFEREE_FRAMES')}
def upperroot(q):
    k=S.Integer(10)**18
    return (S.integer_nthroot(int(q*k*k),2)[0]+1)/k
for j,P in enumerate(data['FRAMES']+data['REFEREE_FRAMES'],1):
    F=list(map(S.Matrix,P))
    A=[x.T*(x*x.T).inv()*x for x in F]
    assert all(p*p==p and p*A[(i+1)%5]==S.zeros(5) for i,p in enumerate(A))
    T=sum(A,S.zeros(5))-2*S.eye(5)
    intervals=T.charpoly().as_poly().intervals(eps=S.Rational(1,10**18))
    (low,v),_=intervals[-1]
    assert 0<low<=v<S.Rational(1,4)
    b2={}
    for i in range(5):
        Y=A[i]*A[(i+2)%5]
        if Y.rank()!=1:continue
        b2[i]=(Y*Y.T).trace()
        b=upperroot(b2[i])
        X=A[(i-2)%5]*Y*A[(i+4)%5]
        assert X.rank()==1 and 0<b<1 and b*b>b2[i]
        assert (v*(1-b2[i]+(1+b)*v))**2<(X*X.T).trace()

    mids=[i for i in range(5) if len(P[i])==len(P[(i+2)%5])==1]
    tested=[]
    for i in mids:
        keys=[(i-2)%5,i,(i+2)%5]
        m=min(keys,key=b2.get)
        l,r=[b2[h] for h in (keys[0],keys[-1])]
        assert v**2<l*(1-l)*r*(1-r) or m!=i
        assert l*(1-l)*r*(1-r)>(b2[m]/(1+upperroot(b2[m])-S.Rational(1,10**18)))**2
        tested.append((i,m))
    print(j,'excess',float(v),'verified cuts',len(b2),'ray pair to minimum',tested)
