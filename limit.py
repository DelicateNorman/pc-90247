"""Scalar verification from the unsimplified mixed-term estimate, by two methods."""
import math
from fractions import Fraction as F
import sympy as s
if not __debug__:raise ValueError("enable assertions")
k=s.sqrt(2)
c=s.Rational(947,500)
d=s.Rational(5,4)
z=s.Symbol("z")
l=1+c*z*z
p=(s.Rational(1,2)+z)/l
raw=c*(1+l)*l*l-2*(k*(1-p)+d*d/(2*k)*p+(1+(2-d)*l)*p+(d-1)*z)
Q=c**5*z**8+5*c**4*z**6+9*c**3*z**4-2*c*z**3+(7*c*c-(2*k+s.Rational(3,4))*c)*z**2+(39*k/32-4)*z+2*c-s.Rational(7,4)-89*k/64
assert s.cancel(raw*l-Q)==0
assert s.expand(9*c**3*z**4-2*c*z**3+z**2/(9*c)-z**2*(9*c*c*z-1)**2/(9*c))==0
a,b=s.Rational('1.41421'),s.Rational('1.41422')
assert a*a<2<b*b
assert 7*c*c-(2*b+s.Rational(3,4))*c-1/(9*c)>s.Rational('18.27')
assert 39*a/32-4>s.Rational('-2.277')
assert 2*c-s.Rational(7,4)-89*b/64>s.Rational('0.0713')
assert 4*s.Rational('18.27')*s.Rational('.0713')-s.Rational('2.277')**2==s.Rational(207,8000)
print("symbolic polynomial, completed square, rational strict comparison")

# Direct rational interval subdivision at V=c M, with no expansion.
# At the switch p=(1/2+z)/l and z<=1/2 by the two-projection score bound.
def cover(c,divisions):
    k0=F(math.isqrt(2*10**24),10**12)
    k1=k0+F(1,10**12)
    assert k0*k0<2<k1*k1
    d=F(5,4)
    slack=[]
    for j in range(divisions):
        x=F(j,2*divisions)
        y=F(j+1,2*divisions)
        low=1+c*x*x
        high=1+c*y*y
        left=(1+low)*low*low*c
        p=(F(1,2)+y)/low
        assert 0<=p<=1
        # Upper endpoint in p because the net slope is positive.
        right=2*(k1*(1-p)+(d*d/(2*k0)+1+(2-d)*high)*p+(d-1)*y)
        slack.append(left-right)
    return min(slack)
gap=cover(F(947,500),4096)
assert gap>0
assert cover(F(189,100),4096)<0
print("4096 rational cells; lower slack",float(gap),"; 1.89 not certified by this test")
