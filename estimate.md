# Combining the cycle and the projection budgets

Use the [expansion](expansion.md). Place the ten directed terms on a cycle indexed modulo ten. On the right, and in all score subscripts, reduce indices modulo five. Define
$$
 (r_j,v_j,c_j)=
 \begin{cases}
 (d_j^+,p_j^+,a_{j+1}) & j\ \text{even},\\
 (d_{j+1}^-,p_{j+1}^-,a_j)& j\ \text{odd}.
 \end{cases}
$$
Put $\Delta_j=2$ for even $j$, $-2$ for odd $j$, and $\epsilon_j=-\Delta_j/2$. Then $r_j\perp v_j$, and (2) says
$$
 \|r_j\|^2+\|v_j\|^2\le t_j^2 c_j^2,\qquad
 \|v_j\|\le t_{j+\epsilon_j} c_j.
$$
Define $b_j=\|r_j\|/t_j$ and $p_j=\|v_j\|/t_j$ when $t_j>0$; take both zero if $t_j=0$. These are scalars, whereas the earlier $p_i^s$ were vectors. We have
$$
 B=\sum b_j^2,\qquad P=\sum p_j^2,\qquad B+P\le\sum c_j^2=2\lambda .
$$

## Regrouping

Let $R=-\sum\|r_j\|^2-2\sum (r_j,r_{j+1})$. From (3),
$$
 (z,Dz)=R-2\sum_j(r_j+v_j,r_{j+\Delta_j})
 +2\sum_{j\ {\rm odd}}(v_j,v_{j+3})
 +2\sum_{j\ {\rm even}}(v_j,v_{j+1}). \tag{4}
$$

Indeed odd-to-even links in $R$ are the same-site terms and even-to-odd links come from $+-$, each with the diagonal squares as indicated. The first sum after $R$ uses $++$ on even indices and $--$ on odd indices. The last two sums come from $-+$ and $+-$ respectively. In each case the stated parity runs once through all five sites.

By the [signed cycle inequality](cycle.md) (1), and since the unordered distance-two pairs are listed once by $\{j,j+\Delta_j\}$, the first two terms of (4) together are at most
$$
 \begin{aligned}
 &\sum_j\big\{\|r_j\|\|r_{j+\Delta_j}\|-(r_j+2v_j,r_{j+\Delta_j})\big\}\\
 &\le M\sum_j\left(b_j+\sqrt{b_j^2+4p_j^2}\right)b_{j+\Delta_j}
 \le M\left(B+\sqrt{(B+4P)B}\right).
 \end{aligned}
$$
Here orthogonality gives the square root, and $j\mapsto j+\Delta_j$ is a permutation. For odd $j$, $t_jt_{j+3}\le M$, and $j+3$ pairs the odd sites with the even sites bijectively, so the third term in (4) costs at most $M P$.

For even $j$, $c_j=c_{j+1}$. Apply the other-side estimate once on either factor:
$$
 \|v_j\|\|v_{j+1}\|\le
 M c_j \min(p_j,p_{j+1}).
$$
Indeed the products of scores used here are $t_j t_{j+2}$ and $t_{j-1}t_{j+1}$, respectively. The last term costs at most $M\sum_j c_j p_j\le M\sqrt{2\lambda P}$. These estimates do not require $M$ positive.

Consequently with $x=B/(2\lambda)$ we have
$$
 V\lambda(\lambda-1)^2
 \le 2 M\left(1+\sqrt{4x-3x^2}+\sqrt{1-x}\right).
$$
Indeed $(z,Dz)=V\lambda^2(\lambda-1)^2$, and $P/(2\lambda)\le1-x$. Use $\sqrt u\le(u+a^2)/(2a)$ with $a=1.079$ for the first radical and $a=.756$ for the second. The resulting upper bound for the parenthesis is exactly
$$
 K-\frac{3}{2(1.079)}\left(x-\frac{1945}{4536}\right)^2,\qquad
 K=\frac{16387368973}{5781443850}<2.8345.
$$
This rules out $V>0$ when $M=0$. Otherwise, for $V>0$, use $\lambda(\lambda-1)^2>2$ to get $V<K M$.
