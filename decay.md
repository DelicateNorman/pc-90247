# A contraction over one circuit

In [the reduction](reduction.md), set $\beta_i=q_{i+1}/\alpha_i$. We have
$$
 \beta_i<1.21,\qquad \prod_i\beta_i<1/10 . \tag{15}
$$
The first bound uses $q_i\le1$ and $a_i\ge1/\sqrt2$. For the second write $F(t)=q/\alpha$ with $a,q,\alpha$ evaluated at score $t$. This is increasing and log-convex in the log of $t$. Indeed $q=t^2/a^4$ and $\alpha^{-1}=(1+a^{-1})/2$. The function $-\log a$ is convex in $\log t$ because $1+\sqrt{1-4\exp(2x)}$ is positive and concave in $x$ on the relevant interval, and $-\log$ is convex decreasing. Use convexity and monotonicity of $\log(1+\exp(x))$.

Raise every score below $4/9$ to $4/9$; crossing products still do not exceed $2/9$ since the partner is at most $1/2$. Write the resulting scores as $(8/9)^{u_i}/2$. Then
$$
 0\le u_i\le 1,\qquad u_i+u_{i+2}\ge1 .
$$

The sum of the five log bounds is convex, so a maximum occurs at a vertex of this polytope. At a vertex either every coordinate is integral or all five are one half. Indeed on the fractional coordinates join the pairs whose sum constraint is tight. A path component, including an isolated vertex, permits small alternating perturbations in both directions, since no fractional coordinate is tightly joined to an integral one. The only possible cycle is the whole odd cycle, forcing halves.

At an integral vertex at most two coordinates vanish. At the all-halves point the score is $\sqrt2/3$. By substitution,
$$
 F(1/2)<1.208,\quad F(4/9)<0.404,\quad F(\sqrt2/3)<0.557 .
$$
For example the corresponding $a$ values are larger than $0.7071,0.8538,0.8164$, respectively; substitute in $(1-a^2)(1+a)/(2a^3)$. Since $1.208^2\cdot0.404^3$ and $0.557^5$ are both below $0.1$, this proves (15).

## Tail weights

Set $m=5k$. For $0\le j\le m$ define
$$
 h_{i,j}=2\sup_{n\ge m-j}\prod_{p=0}^{n-1}\beta_{i+p}.
$$
Here $n$ is an integer and the empty product is one. Only the first five lengths in the supremum are needed by (15). The weights are nondecreasing in $j$, and
$$
 h_{i,m}\ge2,\quad h_{i,j}=\beta_i h_{i+1,j+1}\quad (j<m),\qquad
 h_{i,0}\le2(1.21)^4 10^{-k}<5\cdot10^{-k}.
$$
