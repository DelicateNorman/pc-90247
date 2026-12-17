# Two adjacent rays in chord order suffice

**Theorem.** Suppose two projections at distance two in physical order have rank one. In any finite complex dimension, $V\le M$. Positive equality forces a reducing symmetric qutrit. In particular $V\le M$ holds for **every** pentagon in dimension at most five, and the constant one is sharp already in dimension three.

If one chord overlap is zero, the off-diagonal part $G-I$ of the Gram operator is supported on a path. Alternating signs on that path take it to its negative. Since $G\ge0$, we obtain $G\le2I$ and hence $V\le0$ (the all-zero tuple is immediate). In particular, a zero projector poses no difficulty. Assume $V>0$.

## Choice of the cut

Use chord order $(E,[u],[v],L,Z)$ as in the [earlier special case](rays.md), now with **no** codimension hypothesis. Consider just the three consecutive amplitudes
$$
 a=\|Eu\|,\qquad d=|\langle u,v\rangle|,\qquad c=\|Lv\|,\qquad b=\min(a,d,c).
$$
Each has a ray endpoint, so each corresponding overlap block has rank one, and its score is $f(x)=x\sqrt{1-x^2}$ at amplitude $x$. Since $Ev=Lu=EL=0$,
$$
 d=|\langle (I-E-L)u,(I-E-L)v\rangle|\le\sqrt{(1-a^2)(1-c^2)}.
$$
Thus $0<b\le d\le 1-b^2$, i.e. $b\le r=(\sqrt5-1)/2$. Also $a,c\le\sqrt{1-b^2}$ because $a^2+d^2,c^2+d^2\le1$.

Both $a,c$ lie in $[b,\sqrt{1-b^2}]$ and the two outer edges cross. Hence
$$
 M\ge f(a) f(c)\ge f(b)^2=b^2(1-b^2)\ge\frac{b^2}{1+b}.
$$
The middle comparison uses $f(x)^2-f(b)^2=(x^2-b^2)(1-x^2-b^2)$. The last uses $(1-b^2)(1+b)-1=b(1-b-b^2)$. Apply (8) in the [rank-one cut](channel.md) to whichever of the three edges realizes $b$, rotating the four-vertex path accordingly. Its two flank scores always make an allowed crossing pair, even if one flank has **no** ray endpoint. This gives $V\le M$, strictly for $b<r$.

## Equality

If $V=M>0$, then $b=r$ and $a=d=c=r$ by the displayed upper bound on $d$. Equality in Cauchy–Schwarz forces the two residuals to be parallel. After fixing phases we have
$$
 u=r e+\sqrt{1-r^2}\,h,\qquad v=r f+\sqrt{1-r^2}\,h
$$
for orthonormal $e\in\operatorname{ran}E,\ f\in\operatorname{ran}L,\ h\in\ker(E+L)$. The space they span reduces the first four projections. Enlarge $Z$ to $\widehat Z=I-\Pi$ for $\Pi$ the projection onto the span of $u,v$. This leaves the first four projections unchanged and makes the same three-space reducing for the fifth. Outside, the enlarged sum is $E+L+I\le2I$.


Inside, the fifth ray is spanned by $r e+r f-r\sqrt{r}\,h$ (use $r^2+r=1$). Hence the five consecutive overlaps are $r$, real positive. Fourier diagonalization gives a simple top eigenvalue $\sqrt5$ with top vector proportional to the sum of the five unit vectors. Its projection on the fifth ray is nonzero. Since $V=M\ge f(r)^2=\sqrt5-2$, the enlargement does not increase the top eigenvalue. The positive difference $\widehat Z-Z$ must therefore kill the top vector. This puts the fifth ray in $Z$, so the original tuple also reduces on this symmetric qutrit. The qutrit by itself attains equality.

## Dimension five

For completeness, apply Ma's core reduction (Theorem B). Remove joint eigenvectors, each of which gives at most two occupied sites. They reduce every projection and give zero commutators. A positive excess must survive in the remaining core, of some dimension $n\le5$. Write its ranks in physical order as $k_i$; all are positive as noted above. The ranges at $i,i+2$ have zero intersection, since a common vector would be killed by the other three projections and would be a joint eigenvector. Both ranges lie in the kernel at $i+1$. Consequently
$$
 k_i+k_{i+1}+k_{i+2}\le n\le5.
$$
Every consecutive physical triple contains a ray. If there were no two rays at physical distance two, the ray positions would lie within a single adjacent pair, leaving a consecutive triple with no ray. Thus the theorem applies in the core. This covers both profiles in Ma's §7, including $(2,1,2,1,1)$, and proves the dimension claim.
