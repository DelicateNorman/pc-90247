"""Direct physical-space audit for the folded estimate, not a proof."""
import numpy as np
from numpy.linalg import norm,eigh
from stress import random,gram
if not __debug__:raise ValueError("enable assertions")
def check(W):
    P=[u@u.conj().T for u in W]
    T=[norm(p@P[i-3]-P[i-3]@p,2) for i,p in enumerate(P)]
    M=max(T[i]*T[i-1] for i in range(5))
    assert max(norm(p@P[i-1]) for i,p in enumerate(P))<1e-10
    v,U=eigh(sum(P))
    lam=v[-1]
    x=U[:,-1]
    S=[P[(i*2)%5] for i in range(5)]*3
    F=[T[(i*2)%5] for i in range(5)]
    r,w=[],[]
    for i in range(5):
        r.append([])
        w.append([])
        for a,b,c in [(i+1,i,i-1),(i,i+1,i+2)]:
            y=S[b]@S[a]@x
            w[-1].append(S[c]@y)
            r[-1].append(y-w[-1][-1]-S[a]@y)
    r,w=np.asarray(r),np.asarray(w)
    s,h=(r[:,0]+r[:,1])/np.sqrt(2),(r[:,0]-r[:,1])/np.sqrt(2)
    C=sum(np.vdot(w[i,0],r[i-3,0])+np.vdot(w[i,1],r[i-2,1]) for i in range(5)).real
    Q=-(norm(np.sum(s,axis=0))**2+norm(np.sum(h,axis=0))**2)
    Q+=4*np.vdot(h,np.roll(h,1,axis=0)).real
    O=E=0

    for i in range(5):
        L=S[i]@S[i+1]@S[i+2]@S[i+3]@S[i+4]
        O+=np.vdot(x,L@x).real
        E+=np.vdot(x,L@S[i]@x).real
        assert norm(L@S[i],2)<=M**1.5+1e-12
    ell=lam-1
    assert abs(ell*O-E+C/2)<2e-11
    assert ell*O-E<=lam*M/2+2e-11
    d=1.25
    V=lam-2
    a=1+(2-d)*ell
    assert abs(V*lam**2*ell**2-(Q-d*C+2*a*O+2*(d-1)*E))<2e-10
    F=np.array(F)+1e-8
    N=max(F*np.roll(F,2))
    p=norm(w/F[:,None,None])**2/(2*lam)
    B=np.sqrt(2)-d*d/(2*np.sqrt(2))
    assert Q-d*C<=2*lam*N*(np.sqrt(2)-B*p)+1e-10
    assert O<=lam*N*p+1e-10
    if V>0:
        assert V*lam*ell**2<=2*M*(np.sqrt(2)+((1-B)/ell+2-d)*(.5+np.sqrt(M))+(d-1)*np.sqrt(M))+1e-9
        assert V<=1.894*M+1e-10
    return V,M


for n,q in [(5,[1]*5),(9,[3]*5),(12,[4,3,5,2,4]),(18,[5,7,5,4,6])]:
    R=[check(random(n,q)) for _ in range(128)]
    print(n,'positive',sum(v>1e-10 for v,m in R),'of',len(R))
A=np.eye(5)
print('zero scores',check([A[:,:1],A[:,:0],A[:,:1],A[:,:0],A[:,:0]]))
X=np.triu(np.full((3,3),.51),1)
v,m=check(gram(X))
assert np.allclose(X@X@X,0) and v>.0199
print('nilpotent test',v,m)
for a,b in [(.53031,.07725),(.50001,.00002)]:
    r=np.sqrt((2*b-1)*(a*a+a-1)/(2*(a-b)))
    y=np.sqrt((1-2*a)*(b*b+b-1)/(2*(a-b)))
    print('cyclic',check(gram(np.array([[a,r,0],[-r,-.5,y],[0,-y,b]]))))
