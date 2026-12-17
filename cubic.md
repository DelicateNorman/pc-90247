# A cubic restriction when the violation is appreciable

There is a second bound independent of (1)–(4). Use the same chord projections $A_i$ and $\lambda=2+V>2$. On $\bigoplus_{i=0}^4\operatorname{ran} A_i$ write $U$ for summing the five components into the ambient space. Let $X$ have only cyclic blocks $X_{i,i+1}=A_i|_{\operatorname{ran} A_{i+1}}$. Then
$$
 UU^*=S,\qquad U^*U=I+X+X^*,\qquad \lambda_{\max}(X+X^*)=1+V=2a.
$$
For a fifth root $\zeta$, conjugating by the diagonal phases $\zeta^i$ gives $I+\zeta X+\bar\zeta X^*\succeq0$.

The operator norm obeys $\|X^3\|\le M$. Indeed each row and column contains at most one nonzero block in this power. Its $(i,i+3)$ block is the restriction of
$$
 A_i A_{i+1} A_{i+2} A_{i+3}
 =[A_i,A_{i+1}]\,[A_{i+2},A_{i+3}],
$$
by the forbidden products, and $t_i t_{i+2}\le M$.

## Two-vector compression

We may replace $X$ by $X\oplus X^*$, preserving these conclusions. Take a unit top eigenvector of the original Hermitian part and use it in both copies, divided by $\sqrt2$, giving a symmetric unit vector $e$. In the new space $X e=a e+r f$ where $r\ge0$ and $f$ is an antisymmetric unit vector (arbitrary if $r=0$). Hence the compression to $(e,f)$ is
$$
 \begin{pmatrix}a&-r\\r&b\end{pmatrix},\quad b\in\mathbb R,\qquad
 \langle e,X^3 e\rangle=a^3-(2a+b)r^2 .
$$

In fact exchanging the summands takes $X$ to $X^*$, and $X^*e=a e-r f$. The cubic identity uses only the first and last factors on $e$, so it does not assume that a compression preserves cubes.

Put $d=(1+\sqrt5)/4=-\cos(4\pi/5)$ and $c=1/(4d)$. Compressing the positivity constraint at $\zeta=\exp(4\pi i/5)$ gives
$$
 1-2da\ge0,\qquad 4(1-d^2)r^2\le(1-2da)(1-2db).
$$
In particular $V\le\sqrt5-2$. As $1+2b\ge0$ at the trivial phase and $a>1/2$, we have $2a+b>0$. The quadratic $(2a+b)(1-2db)$ is maximal at $b=c-a$, with value $2d(a+c)^2$. Therefore
$$
 M\ \ge\ a^3-\frac{d(1-2da)(a+c)^2}{2(1-d^2)}
 =F(V),
$$
where
$$
 F(v)=\left(2+\frac{2\sqrt5}{5}\right)\left(\frac{1+v}{2}\right)^3
 -\left(\frac38+\frac{3\sqrt5}{40}\right)\frac{1+v}{2}
 -\frac{\sqrt5}{20}.
$$
As $F(0)<0$ and $F''>0$ on the positive half line, $F(v)/v$ is strictly increasing there, since $vF'(v)-F(v)>0$. At $v=\sqrt5-2$ the bound gives $M\ge\sqrt5-2$, attained for scalar overlaps $X_{i,i+1}=(\sqrt5-1)/2$: the five Fourier eigenvalues of the Gram are nonnegative, and the squared commutator score is then $\sqrt5-2$.

## Consequences

At each left endpoint $q$ below, $C F(q)-q>0$ by substitution, using $2.236067977499<\sqrt5<2.236067977500$ (square both endpoints). Thus $V<C M$ throughout $V\ge q$.

$$
\begin{array}{c|ccccc}
 q & 0.05668 & 0.06 & 0.1 & 0.19864 & 0.2\\ \hline
 C & 2 & 1.907 & 1.404 & 1.06787183 & 1.066
\end{array}
$$

In particular the strict lower witness in the original proposal lies below the fourth threshold and beats the ratio permitted above it. Thus the supremum defining $C_*$ is unchanged if we restrict to $0<V<0.19864$. This last deduction uses the earlier witness; neither upper bound depends on it.
