"""Numerical tests of the actual synthesis, not a proof of the reduction."""
import numpy as np
from numpy.linalg import eigh,svd,qr,norm
if not __debug__:raise ValueError("enable assertions")
rng=np.random.default_rng(417)
def star(a):return a.conj().T
def unit(n):return qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def root(X):
    d,U=eigh(X)
    assert d.min()>0
    return (U*np.sqrt(d))@star(U)
def score(A):
    d=svd(A,compute_uv=False)
    return max(d*d*(1-d*d))
def instance(n):
    # Size n of each large singular space. One additional low direction.
    r=2*n+1
    eye=np.eye(r,dtype=complex)
    L=eye[:,:n]
    R=[]; C=[]; X=[]; B=[]
    for i in range(5):
        U=unit(n)
        C.append(.122*np.eye(n)+.003*unit(n))
        R.append(np.vstack((C[i],root(np.eye(n)-star(C[i])@C[i]),np.zeros((1,n)))))
        B.append((U*rng.uniform(.896,.899,n))@star(U))
        X.append(L@B[i]@star(R[i])+.015*np.outer(eye[:,-1],eye[:,-1]))
    A=np.zeros((5*r,5*r),complex)
    for i in range(5):
        j=(i+1)%5
        A[i*r:i*r+r,j*r:j*r+r]=X[i]
    G=A+star(A)+np.eye(5*r)
    v,W=eigh(G)
    assert v[0]>0 and v[-1]>2
    frames=(np.sqrt(v)[:,None]*star(W)).reshape(5*r,5,r).transpose(1,0,2)
    return X,L,R,C,B,frames,v[-1]-2,W[:,-1].reshape(5,r)

def run(n,k):
    X,L,R,C,B,U,V,top=instance(n)
    T=np.array(list(map(score,X))) # squared
    assert np.max(T*np.roll(T,2))<(2/9)**2
    a=np.sqrt((1+np.sqrt(1-4*T))/2)
    q=(1-a*a)/a**2
    alpha=2*a/(1+a)
    beta=np.roll(q,-1)/alpha
    m=5*k
    K=2*m
    assert np.prod(beta)<.1
    def weight(i,j):
        if j==0:return 0.
        return 2*max(np.prod([beta[(i+z)%5] for z in range(y)])
                     for y in range(m-j,m-j+5))
    H=[np.repeat([weight(i,j) for j in range(m)],2) for i in range(5)]
    I=np.eye(2*n+1)
    def incoming(i):return R[i-1]-L@C[i-1]
    right=[star(L)@top[i] for i in range(5)]
    left=[np.linalg.lstsq(incoming(i),top[i],rcond=None)[0] for i in range(5)]
    D=[np.column_stack([right[i],left[(i+1)%5]]) for i in range(5)]
    F=[qr(d)[0] for d in D]
    # Preserve earlier layer bases exactly when adding two new directions.
    def extend(i):
        y=C[i-1]@F[i-1][:,-2:]
        for _ in range(2):y-=F[i]@(star(F[i])@y)
        assert svd(y,compute_uv=False)[-1]>1e-10
        return np.column_stack([F[i],qr(y)[0]])
    for _ in range(1,m):F=[extend(i) for i in range(5)]


    # Use ambient-space columns and ordinary QR, not the proof's metric.
    J=[]
    escape=0.
    for i in range(5):
        j=(i+1)%5
        tail=C[i]@F[i]-F[j]@(star(F[j])@C[i]@F[i])
        escape=max(escape,norm(tail,2))
        assert norm(tail[:,:-2])<1e-9
        A=np.column_stack([incoming(i)@F[i-1],L@F[i],I[:,-1]])
        pads=np.zeros((5*K,2*K+1))
        pads[((i-1)%5)*K:((i-1)%5+1)*K,:K]=np.diag(np.sqrt(H[i-1]))
        pads[i*K:i*K+K,K:2*K]=np.diag(np.sqrt(H[i]))
        J.append(qr(np.vstack((U[i]@A,pads)))[0])
        test=np.concatenate([U[i]@top[i],np.zeros(5*K)])
        assert norm(J[i]@(star(J[i])@test)-test)<1e-9
    assert escape>1e-6
    A=np.column_stack(J)
    v=np.linalg.eigvalsh(star(A)@A)[-1]-2
    assert A.shape[1]==5+100*k and v>=V-1e-9
    new=[]
    for i in range(5):
        assert norm(star(J[i])@J[i-2])<1e-9
        cross=star(J[i])@J[(i+1)%5]
        s=svd(cross,compute_uv=False)
        assert s[K-1]>=a[i]-10*(1-a[i])*10**(-k)-1e-9
        assert s[K]<=np.sqrt(1-a[i]**2)+1e-9
        new.append(score(cross))


    ratio=max(np.array(new)/T)
    assert ratio<=1+25*10**(-k)
    print('dimensions',U.shape[1],A.shape[1],'excess',V,v,
          'largest escape',escape,'max squared score ratio',ratio,flush=True)
if __name__=='__main__':
    for n,k in [(18,1),(31,2),(49,4),(79,7)]:run(n,k)
