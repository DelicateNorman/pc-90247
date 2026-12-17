"""Numerical probe in chord order with mixed ranks; proof is analytical."""
import numpy as np
from numpy.linalg import qr,norm,eigvalsh
if not __debug__:raise ValueError("enable assertions")
rng=np.random.default_rng(2801)
def iso(d,k):
    return qr(rng.normal(size=(d,k))+1j*rng.normal(size=(d,k)))[0]
def ray_cut(d,j,k,l,co):
    # Split E, L, remaining space. Vary the angle of residuals, including alignment.
    I=iso(d,d)
    E,L=I[:,:j],I[:,j:j+k]
    h,g=I[:,j+k:j+k+1],I[:,j+k+1:j+k+2]
    x,y=rng.uniform(.015,.985,2)
    u=np.sqrt(x)*E@iso(j,1)+np.sqrt(1-x)*h
    v=np.sqrt(y)*L@iso(k,1)+np.sqrt(1-y)*(co*h+np.sqrt(1-co**2)*g)
    Z=iso(d,l)
    B=qr(np.column_stack([u,v]))[0]
    Z=qr(Z-B@(B.conj().T@Z))[0]
    return [W@W.conj().T for W in (E,u,v,L,Z)]
def audit(A):
    def p(i):return A[i%5]
    assert max(norm(p(i)@p(i+2)) for i in range(5))<1e-10
    t=[norm(p(i)@p(i+1)-p(i+1)@p(i),2) for i in range(5)]
    M=max(t[i]*t[i-2] for i in range(5))
    v=eigvalsh(sum(A))[-1]-2
    assert v<=M+1e-10
    x=[norm(p(i)@p(i+1),2) for i in range(3)]
    b=min(x)
    assert b*b/(1+b)<=M+1e-10

    for i,b in enumerate(x):
        m=norm(p(i-1)@p(i)@p(i+1)@p(i+2),2)
        assert m<=M+1e-10
        if v>0:assert v*(1-b*b+(1+b)*v)<=m+1e-10
    return v,M,np.argmin(x)
for X in [(5,2,1,2),(6,2,2,2),(9,2,4,3),(12,3,5,9),(19,7,10,15)]:
    samples=[audit(ray_cut(*X,co)) for co in (0,.25,.85,.99,1) for _ in range(60)]
    P=[i for v,m,i in samples if v>1e-9]
    print(X,len(samples),'positive minima',np.bincount(P,minlength=3))
# Test non-ray middle spaces by adding one isolated direction to each ray.
P=ray_cut(7,2,3,3,1.)
Q=[np.pad(p,((0,2),(0,2))) for p in P]
Q[1][7,7]=Q[2][8,8]=1
assert np.linalg.matrix_rank(Q[1]@Q[2])==1
assert np.allclose(audit(P)[:2],audit(Q)[:2])
print("rank-one overlap with two rank-two endpoints")
