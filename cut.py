"""Check the resolvent, scalar comparison, and equality on the ray cut."""
import sympy as S
if not __debug__: raise ValueError("enable assertions")
v,b,g,s,A,C,H,z=S.symbols("v b g s A C H z")
f=(v*(1-g)+b**2*(1+g))/(b**2-v**2)-g*(s/v+(1-s)/(1+v))-1
assert S.factor(f*v*(1+v)*(b**2-v**2)-
               (v**2*((1+v)**2-g*(1-b**2))-s*g*(b**2-v**2)))==0
assert S.factor((1-A)*C/H*(1-(1-A)*C/H)-A*C*(1-A)/H**2).subs(H,A+C-A*C)==0
D=(2*z*(1-z)+z**2*(1-z)**2)/(1-z**2)
L=1-3*z+z*z
assert S.cancel((D-z/(1-z))*(1-z**2)/z-(1+z)*L)==0
assert S.cancel((1-z-D)*(1+z)-(1+z)*L)==0
r=(S.sqrt(5)-1)/2
a=r**2
m=r**3
assert S.simplify((1-a)**2-r**2)==0
assert S.simplify((m**2*((1+m)**2-a**2))*(1-r**2)-a**2*(r**2-m**2))==0
print("rank-one update, score and comparison branches, equality checked")
