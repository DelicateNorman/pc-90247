"""Numerical audit from original-order subspaces, not a proof."""
import numpy as np
from numpy.linalg import eigh,norm
if not __debug__:raise ValueError('enable assertions')
rng=np.random.default_rng(8092)
def unit(d,n):
    return np.linalg.qr(rng.normal(size=(d,n))+1j*rng.normal(size=(d,n)))[0]
def random(d,r):
    U=[]
    for i,n in enumerate(r):
        w=unit(d,n)
        if i:
            B=U[-1] if i<4 else np.linalg.qr(np.column_stack([U[-1],U[0]]))[0]
            for _ in range(2):w-=B@(B.conj().T@w)
            w=np.linalg.qr(w)[0]
        U.append(w)
    return U
def gram(X):
    T=np.roll(np.eye(5),1,axis=1)
    A=np.kron(T,X)
    n=len(X)
    d,U=eigh(np.eye(5*n)+A+A.conj().T)
    assert d[0]>-1e-11
    z=np.sqrt(np.maximum(d,0))[:,None]*U.conj().T
    return [z[:,(3*i%5)*n:(3*i%5+1)*n] for i in range(5)]
def dot(a,b):return np.vdot(a,b).real
def audit(U):
    N=U[0].shape[0]
    P=[W@W.conj().T for W in U]
    A=lambda i:P[2*i%5]
    assert max(norm(P[i]@P[(i+1)%5]) for i in range(5))<3e-12
    T=[norm(p@P[(i+2)%5]-P[(i+2)%5]@p,2) for i,p in enumerate(P)]
    M=max(T[i]*T[(i+1)%5] for i in range(5))
    S=sum(P)
    ev,L=eigh(S)
    lam=ev[-1]
    V=lam-2
    w=L[:,-1]
    D=S-2*np.eye(N)
    v=[None]*10
    z=np.zeros(N,complex)
    r=v.copy()
    t=np.array([T[2*i%5] for i in range(10)])
    c=np.zeros(10)

    for i in range(5):
        for s in (1,-1):
            a=A(i+s)@w
            x=A(i)@a
            j=(i if i%2==0 else i+5) if s==1 else (i-1 if i%2==0 else i+4)
            assert 0<=j<10 or j==-1
            v[j]=A(i-s)@x
            r[j]=x-A(i+s)@x-v[j]
            c[j]=norm(a)
            z+=x
    r,v=np.array(r),np.array(v)
    assert norm(z-lam*(lam-1)*w)<1e-11
    l=norm(r,axis=1)
    d=norm(v,axis=1)
    assert max(np.sqrt(l*l+d*d)-t*c)<1e-11
    for i in range(0,10,2):
        assert max(d[i]-t[i-1]*c[i],d[i+1]-t[(i+2)%10]*c[i+1])<1e-11
    q=-dot(r,r)-2*dot(r,np.roll(r,-1,axis=0))
    assert q<=l@np.roll(l,-2)+dot(r,np.roll(r,-2,axis=0))+1e-12
    for j in range(10):
        q-=2*dot(r[j]+v[j],r[(j+(2 if j%2==0 else -2))%10])
        q+=2*dot(v[j],v[(j+(1 if j%2==0 else 3))%10])
    assert abs(q-dot(z,D@z))<1e-10
    mask=t>1e-12
    b=norm(l[mask]/t[mask])**2
    p=norm(d[mask]/t[mask])**2
    assert b+p<=2*lam+1e-9
    assert q<=M*(b+p+np.sqrt(b*(b+4*p))+np.sqrt(2*lam*p))+1e-9

    if V>1e-11:
        assert V*lam*(lam-1)**2<=M*2*2.834477+1e-9
        assert V<=M*2.834477+1e-9
        a=(1+V)/2
        f=(2+2/np.sqrt(5))*a**3-(3/8+3*np.sqrt(5)/40)*a-np.sqrt(5)/20
        # use the directed path in physical space instead of the direct sum
        expectation=sum(dot(w,A(i)@A(i+1)@A(i+2)@A(i+3)@w) for i in range(5))/lam
        assert f<=abs(expectation)+1e-11<=M+1e-10
    return V,M

if __name__=='__main__':
    for n,ranks in [(4,[1]*5),(6,[2]*5),(9,[3]*5),(13,[3,5,4,2,5]),(17,[6,6,5,4,4])]:
        R=[audit(random(n,ranks)) for _ in range(160)]
        print(n,'positive',sum(V>1e-10 for V,M in R),'of',len(R),flush=True)
    E=np.eye(5)
    print('orthogonal',audit([E[:,i:i+1] for i in range(5)]))
    print('two copies',audit([E[:,:1],E[:,:0],E[:,:1],E[:,:0],E[:,:0]]))
    print('symmetric',audit(gram(np.array([[(np.sqrt(5)-1)/2]]))))

    # Cyclic lower witness from the question.
    a,b=.53031,.07725
    r=np.sqrt((2*b-1)*(a*a+a-1)/(2*(a-b)))
    y=np.sqrt((1-2*a)*(b*b+b-1)/(2*(a-b)))
    V,M=audit(gram(np.array([[a,r,0],[-r,-.5,y],[0,-y,b]])))
    assert 1.06787183<V/M<1.06787185
    print("cyclic example",V,M,V/M)

def cut(A,C,s,d,k,n):
    # In chord order E, u, v, L, Z. Phases and directions need not be real.
    F=unit(d,d)
    E,L,h=F[:,:k],F[:,k:-1],F[:,[-1]]
    u=np.sqrt(A)*E[:,[0]]+np.sqrt(1-A)*h
    v=np.sqrt(C)*L[:,[0]]+np.sqrt(1-C)*h
    H=A+C-A*C
    if H==0:
        Z=F[:,:n]
    else:
        w=(np.sqrt(A*C)*h-np.sqrt(C*(1-A))*E[:,[0]]-np.sqrt(A*(1-C))*L[:,[0]])/np.sqrt(H)
        J=np.column_stack([E[:,1:],L[:,1:]])@unit(d-3,d-3)
        Z=np.column_stack([np.sqrt(s)*w+np.sqrt(1-s)*J[:,[0]],J[:,1:n]])
    V,M=audit([E,L,u,Z,v])
    assert V<=M+1e-11
    if V>1e-8:
        r=(1-A)*(1-C)
        assert abs(H*V**2*((1+V)**2-A*C)-s*A*C*(r-V**2))<1e-11
        assert M**2+1e-11>=s*A*C*r/H*max(1-A,C/H)
    return V,M


if __name__=='__main__':
    for d,k,n in [(5,2,2),(8,2,4),(13,6,8),(14,1,1)]:
        for j in range(125):
            A,C=sorted(rng.random(2))
            cut(A,C,rng.random(),d,k,n)
        for A,C in [(0,0),(0,1),(0,.31),(.6,1),(1,1),(.004,.004),(.005,.98)]:
            for s in [0,.5,1]:cut(A,C,s,d,k,n)
        print("ray cut",d,k,n,"146 passed")
    a=(3-np.sqrt(5))/2
    V,M=cut(a,a,1,5,2,1)
    assert abs(M-V)<1e-11 and abs(M-np.sqrt(5)+2)<1e-11
    print("ray cut equality",V,M)
