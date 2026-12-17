# Two rays in either position

The condition in the [dimension-five proof](five.md) can be relaxed: **any two rank-one projections suffice** for $V\le M$, even when they are consecutive in physical order. Here is the other case. In chord order the two rays are at distance two, so four distinct edges have a ray endpoint. We may assume $V>0$, so all overlaps are nonzero.

Take the smallest amplitude $b$ among those four edges. At each ray the two incident amplitudes have sum of squares at most one, because the other ends are orthogonal. Thus $0<b\le1/\sqrt2$ and all four amplitudes lie between $b$ and $\sqrt{1-b^2}$. Just as before, they all have score at least $f(b)=b\sqrt{1-b^2}$. At least two of the four edges cross. Hence $M\ge f(b)^2$.

Put $r=(\sqrt5-1)/2$. For $b\le r$, apply (8) at a minimizing edge, since $f(b)^2\ge b^2/(1+b)$. For $b\ge r$ use $M\ge f(b)^2\ge f(r)^2=\sqrt5-2\ge V$, the last step by the [phase bound](cubic.md). Both comparisons are strict for $b\ne r$. Positive equality forces $V=\sqrt5-2$.

At that endpoint the two phase inequalities for $X$ at $\exp(\pm4\pi i/5)$ have zero expectation at $\xi=(A_i u)_i$, hence kill it. Subtraction and $(X+X^*)\xi=(1+V)\xi$ give $X\xi=X^*\xi=r\xi$. Thus $A_i A_{i\pm1}u=r A_i u$. Consecutive $A_i u$ have equal lengths by taking inner products; none vanish. Their normalizations have the symmetric qutrit Gram matrix. Their span reduces all five projections by these same equations and the two-step zeros.

Consequently, after removing joint directions as in the dimension-five proof, the only possible rank lists of a six-dimensional counterexample are $(1,2,2,2,2)$ up to rotation and $(2,2,2,2,2)$. Indeed if there is a single ray, the consecutive triples avoiding it must consist entirely of twos, by the triple bound. If there are no rays the same argument applies everywhere. We make no claim of existence or exclusion for these two lists.

## Why four projections alone do not suffice

One might hope to replace $M$ in the problem by the largest norm of $A_i A_{i+1}A_{i+2}A_{i+3}$, namely $\|X^3\|$. In arbitrary dimension **no finite coefficient** works with that replacement.

Set $q=51/100$ and take the $3\times3$ strictly upper triangular matrix $J$ with all three entries above the diagonal equal to $q$. Form a block Gram with five diagonal identity blocks, blocks $J$ in positions $(i,i+1)$ in chord order, their adjoints in reverse positions and all others zero. The five Fourier blocks are $I+\zeta J+\bar\zeta J^*$ for $\zeta^5=1$. Their leading minors are
$$
 1,\quad 1-q^2,\quad 1-3q^2+2q^3\operatorname{Re}\zeta,
$$
all positive since $\operatorname{Re}\zeta>-0.81$. Factoring the Gram therefore gives five isometric frames in dimension 15. Their projections have the required two-step zeros. The block $\zeta=1$ has eigenvalue $1+2q$, so $V\ge1/50$. Yet the successive overlaps in these frames are all $J$, and $J^3=0$. This also explains why using (12) in isolation would lose essential information from the residual terms.
