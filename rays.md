# A class with sharp coefficient one

Use chord order $(E,[u],[v],L,Z)$, where $[u]=uu^*$ for a unit vector and likewise for $v$. Suppose that $E+L=I-[h]$ for a unit vector $h$. We prove $V\le M$, without restrictions on the ranks of $E,L,Z$. In particular this covers the five-dimensional profile $(2,2,1,2,1)$ in **physical order**, singled out by Ma in Theorem B and at the end of §7. The argument refines his rank reduction by retaining the overlap with $Z$.

## A scalar equation for positive excess

Set $A=\|Eu\|^2$, $C=\|Lv\|^2$, interchanging the two ends if needed so $A\le C$. Since $Lu=Ev=0$, phases can be chosen so that
$$
 u=\sqrt A\,e+\sqrt{1-A}\,h,\qquad
 v=\sqrt C\,f+\sqrt{1-C}\,h ,
$$
where $e,f$ are unit vectors in the ranges of $E,L$ when their coefficients are nonzero (omit zero terms). Write
$$
 b=\langle u,v\rangle=\sqrt{(1-A)(1-C)},\quad H=1-b^2 .
$$
If $b=1$ then $[u]=[v]=[h]$ and $S\le2I$. Otherwise let $\Pi$ project onto the span of $u,v$, and put
$$
 T=[u]+[v]-\Pi,\qquad R=I-\Pi-Z,\qquad D=S-2I=T-R-[h].
$$
Here $R$ is a projection, since $Zu=Zv=0$. The eigenvalues of $T$ on $\Pi$ are $b,-b$ (take the sum and difference of the rays), and $T$ vanishes on its complement. In particular $b=0$ gives $V\le0$.

Suppose $V>0$. Then $0<V<b$: equality at $b$ would require the unique top direction of $T$, spanned by $u+v$, perpendicular to $h$. Put $g=\|(I-\Pi)h\|^2=AC/H$ by inverting the two-ray Gram matrix. Thus
$$
 \langle h,Th\rangle=2-A-C-(1-g)=b^2(1+g).
$$
Let $s=\|Zh\|^2/g$ if $g>0$ and zero otherwise. The eigenvalue condition for the rank-one subtraction is
$$
 1=\langle h,(T-R-VI)^{-1}h\rangle
 =\frac{V(1-g)+b^2(1+g)}{b^2-V^2}
       -g\left(\frac{s}{V}+\frac{1-s}{1+V}\right).
$$
Indeed $T-R-VI$ is invertible; a nonzero eigenvector must have nonzero pairing with $h$. We used $T^2=b^2\Pi$ and decomposed the orthogonal complement into $Z,R$. Clearing denominators gives
$$
 V^2\big((1+V)^2-AC\big)=s\,\frac{AC}{H}(b^2-V^2). \tag{5}
$$
In particular $A,C,s>0$ and $A,C<1$. This treats the zero cases before any further division.

## Lower bounds on crossing products

Let $t_0,\ldots,t_4$ be the successive chord scores starting at $E,[u]$. For a ray meeting a projection with overlap length $a$, the score is $a\sqrt{1-a^2}$, by taking the off-diagonal block of the projection relative to the ray. In particular $t_0t_2=m=\sqrt{AC}\,b$ and $t_1=b\sqrt H$.


For $t_4$, use the unit vector
$$
 w=\frac{(I-\Pi)h}{\sqrt g}
 =\frac{\sqrt{AC}\,h-\sqrt{(1-A)C}\,e-\sqrt{(1-C)A}\,f}{\sqrt H}.
$$
Then $\|Zw\|^2=s$. Inside the three-space spanned by $e,f,h$, the complement of $\Pi$ is the line of $w$. For $\xi=Zw/\sqrt s$ its component in this three-space is $\sqrt s\,w$. The outside component stays outside under $E$. Thus
$$
 t_4\ge\|\Pi[E,Z]\xi\|=\|\Pi E\xi\|
 =\sqrt{s}\,\|\Pi Ew\|=\sqrt{s}\,\frac{\sqrt{AC(1-A)}}{H},
$$
using $|\langle e,w\rangle|^2=(1-A)C/H$ and $\|\Pi e\|^2=A/H$. Both $t_1t_4$ and $t_2t_4$ count. Hence
$$
 M^2\ge\max\left\{m^2,\frac{s m^2}{H}\max\left(1-A,\frac C H\right)\right\}. \tag{6}
$$


## Comparison

If $V<m$ we are done. If $V\ge m$, (5) gives
$$
 V^2\le\frac{s m^2}{H}\,\frac{1-AC}{(1+m)^2-AC},
$$
strictly for $V>m$. The last fraction is at most $\max(1-A,C/H)$. Equivalently,
$$
 \frac{2m+m^2}{1-AC}\ge
 \min\left(\frac A{1-A},\frac{A(1-C)}C\right). \tag{7}
$$
To check this, fix $A$. Up to $C_0=(1-A)/(2-A)<1/2$ the right side is constant and the left side strictly increases, since $C(1-C)$ does. After $C_0$, multiply both sides by $C/(1-C)$. The right side is then constant and the left side strictly increases, since $C^{3/2}/\sqrt{1-C}$ and $C^2$ both do. Thus it suffices to check $C=A=z$. For $z\le C_0$ we have $1-3z+z^2\ge0$ and the comparison after clearing positive factors reads $(1+z)(1-3z+z^2)\ge0$. For $z\ge C_0$ both signs reverse. This proves (7), hence $V\le M$ by (6).


Positive equality requires $V=m$ and equality in (7), hence $A=C=(3-\sqrt5)/2$. Substitution in (5) gives $s=1$. Then $Zw=w$ and the three-space reduces all five projections. On it the five chord overlaps have modulus $(\sqrt5-1)/2$, with positive cycle product, giving the symmetric qutrit. On its complement $E+L=I$ and $Z$ need not commute with $E$. Conversely the symmetric qutrit already attains equality, so the constant for this class is sharp. Adding other sectors may increase $M$.
