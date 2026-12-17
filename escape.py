"""Exact local stress test of the trial-space estimate, not a full pentagon."""
from sympy import Rational as R, eye,diag,Matrix
if not __debug__:raise ValueError("enable assertions")
def psd(A):
    assert A==A.T
    # Schur complement test over the rationals, including singular pivots.
    while A.rows:
        v=A[1:,0]
        d=A[0,0]
        if d<0 or d==0 and any(v):return False
        A=A[1:,1:] if d==0 else A[1:,1:]-v*v.T/d
    return True

def check(m,angle):
    a=R(5,6)
    q=1/a**2-1
    alpha=2*a/(1+a)
    h=[2*(q/alpha)**(m-j) for j in range(m+1)]
    W=diag(0,*h[1:-1])
    Z=diag(h[0],*h[1:-1])
    I=eye(m+1)
    F=I[:,:m]
    U=I
    for j in range(m):
        t=angle*(-1)**j
        G=I.copy()
        G[j:j+2,j:j+2]=Matrix([[1-t*t,-2*t],[2*t,1-t*t]])/(1+t*t)
        U=U*G
    C=q*U
    assert C.T*C==q*q*I and all(C[i,j]==0 for i in range(m+1) for j in range(i-1))
    r=Matrix([(-1)**j*(j+1) for j in range(m+1)])
    B=a*I+(1-a)*r*r.T/r.dot(r)
    assert psd(B-a*I) and psd(I-B) and C*B!=B*C
    D=(I-F*F.T)*C*F
    A=F.T*C*F
    assert D.rank()==1
    assert psd(q*alpha*Z-A.T*W*A-2*D.T*D)

    # In right coordinates split R into (C, R_perp), R_perp^* R_perp=I-C^*C.
    # Form the two Gram matrices and pairing before simplifying any terms.
    complement=I-C.T*C
    def margin(W):
        d=F.T*F+W
        e=A.T*A+F.T*complement*F+W+A.T*W*A
        n=F.T*B*(C.T*F*A+complement*F)+W
        return n+n.T-(a-2*(1-a)*h[0])*(d+e)
    assert psd(margin(W))
    bad=W.copy()
    bad[m-1,m-1]=0
    assert not psd(margin(bad))
    # Deliberately double the discarded-layer cost in (16).
    assert not psd(q*alpha*Z-A.T*W*A-4*D.T*D)
for m in (5,10,15):
    for t in [R(1),R(4,5),R(6,5)]:check(m,t)
print('9 local rational Grams with transport beyond last layer; two adverse controls each')
