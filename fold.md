# A five-by-five weighted bound

We sharpen the universal estimate. Keep the notation of [the directed expansion](expansion.md) and [identity (4)](estimate.md). The next arguments use (4) but not (1) or the bound obtained from it. All vector pairings in quadratic forms are real.

Let $w_i>0$, indices modulo five, with $w_i w_{i+2}\le1$. For the matrix $H$ with diagonal 1, entries $-1$ at cyclic distance one and $+1$ at distance two, we have
$$
 H+\sqrt2\,\operatorname{diag}(w_i^{-2})\succ0. \tag{9}
$$
Increasing weights only decreases the diagonal, so we may use upper bounds on all five weights. Up to rotation and reflection they can be bounded by
$$
 (\sqrt{x},\sqrt{y},1/\sqrt{x},1/\sqrt{x},1/\sqrt{y}),\qquad x\ge y\ge1.
$$
If all weights are at most one take $x=y=1$. Otherwise choose $w_0=\sqrt x$ maximal and arrange $w_1\ge w_4$. Set $\sqrt y=\max(1,w_1)$; then $w_4\le 1/\sqrt y$ using $w_1w_4\le1$. The remaining bounds follow from the products with $w_0$.

For these upper weights, the successive leading principal minors of the matrix in (9), each **multiplied** by $xy$, are
$$
 \begin{aligned}
 &y(x+\sqrt2),\quad \sqrt2(x+y)+2,\quad 2(x^2+xy+\sqrt2 x+1),\\
 &2x^2(\sqrt2(x-y)+2),\quad 4x^2(y(x-y)+\sqrt2 y-1).
 \end{aligned}
$$
All are positive, proving (9) by Sylvester's criterion.

## Folding the ten terms

At score $i$ let $r_i^+,r_i^-$ denote respectively the even and odd representatives of $r_j$ with $j=i\bmod 5$; thus these are $d_i^+,d_{i+1}^-$ in (2). Write
$$
 s_i=(r_i^++r_i^-)/\sqrt2,\qquad h_i=(r_i^+-r_i^-)/\sqrt2.
$$
Then
$$
 R-2\sum_j(r_j,r_{j+\Delta_j})
 =-\left\|\sum_i s_i\right\|^2-\sum_{i,k}H_{ik}(h_i,h_k).
$$
In fact nearest neighbors switch parity, while distance two preserves it. Each unordered pair in the five-cycle arises twice from the ten-cycle: once from each parity at the starting site.


Use positive upper scores $\tau_i=t_i+\varepsilon$, $\varepsilon>0$, with $N=\max_i\tau_i\tau_{i+2}$ and $w_i=\tau_i/\sqrt N$. Define
$$
 B_s=\sum_i\frac{\|s_i\|^2}{\tau_i^2},\qquad B_h=\sum_i\frac{\|h_i\|^2}{\tau_i^2},\qquad
 P=\sum_j\frac{\|v_j\|^2}{\tau_j^2}.
$$
Then $B_s+B_h+P\le2\lambda$ by (2). The folded expression is at most $\sqrt2 N B_h$, by applying (9) in real coordinates.

## The mixed term

Put $C=\sum_j(v_j,r_{j+\Delta_j})$. For the even representative $k$ of $i$, the vectors paired with $r_i^+,r_i^-$ are $U_i=v_{k-2},W_i=v_{k-3}$ respectively. They lie in the ranges at $i+2$ and $i-1$, respectively. Thus $U_i\perp W_i$, $U_i\perp r_i^-$ and $W_i\perp r_i^+$. It follows that
$$
 C=\sqrt2\sum_i(s_i,U_i+W_i),\qquad
 |C|\le\sqrt2 N\sqrt{B_sP}.
$$
Indeed $\tau_i\tau_{k-2},\tau_i\tau_{k-3}\le N$, and these partners traverse the ten $v$'s once. In particular, for $d\ge0$ and $k_0=\sqrt2$,
$$
 R-2\sum_j(r_j,r_{j+\Delta_j})-dC
 \le N\left(k_0(B_s+B_h)+\frac{d^2P}{2k_0}\right). \tag{10}
$$
This uses $d\sqrt{2B_sP}\le k_0 B_s+d^2P/(2k_0)$. We will take $d=5/4$ and handle the rest of the coefficient of $C$ in (4) using a path identity.
