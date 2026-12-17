"""Check the rational envelope and the cubic comparisons in Q(sqrt(5))."""
import sympy as s
if not __debug__:raise ValueError("enable assertions")
Q=s.Rational
x,a,b,v=s.symbols('x a b v',real=True)
A=Q(1079,1000)
B=Q(756,1000)
p=1+(4*x-3*x**2+A*A)/(2*A)+(1-x+B*B)/(2*B)
K=Q(16387368973,5781443850)
h=s.solve(p.diff(x),x)[0]
assert s.expand(K-p-3*(x-h)**2/(2*A))==0 and K<Q(28345,10000)
print('upper',K, 'quadratic vertex',h)
r=s.sqrt(5)
d=(1+r)/4
c=(r-1)/4
assert s.simplify(2*d*(a+c)**2-(2*a+b)*(1-2*d*b)-2*d*(b+a-c)**2)==0
f=(2+2*r/5)*a**3-(Q(3,8)+3*r/40)*a-r/20
assert s.simplify(f-(a**3-(1-2*d*a)*d*(a+c)**2/(2*(1-d*d))))==0
f=s.expand(f.subs(a,(1+v)/2))
assert f.subs(v,0)<0 and s.simplify(f.subs(v,r-2)-(r-2))==0
for q,C in [('0.04207',K),('0.05668',2),('0.06',Q('1.907')),('0.1',Q('1.404')),('0.19864',Q('1.06787183')),('0.2',Q('1.066'))]:
    y=s.expand(C*f.subs(v,Q(q))-Q(q))
    t=y.coeff(r)
    u=y-t*r
    assert u+t*Q('2.236067977499')>0 and u+t*Q('2.236067977500')>0
    print(q,'strictly below',C)
assert Q('2.236067977499')**2<5<Q('2.236067977500')**2
