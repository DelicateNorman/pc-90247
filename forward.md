# Forward subspaces and the new synthesis

Use the [coordinates](reduction.md) and [weights](decay.md) above. Take a unit top vector of the Gram matrix for the original synthesis $y\mapsto\sum_i U_i y_i$. Write its five components as $T_i(l_i,r_i,f_i)$. Set
$$
 E_i^0=\operatorname{span}\{r_i,l_{i+1}\}\subset H_i,\qquad
 E_i^{j+1}=E_i^0+C_{i-1}E_{i-1}^j
$$
with the plus denoting subspace sum. These spaces are nested by induction, of dimension at most $2(j+1)$. Keep $E_i=E_i^{m-1}$ and write $F_i$ for its orthogonal projection. Layers $0,\ldots,m-1$ are the orthogonal increments starting with $E_i^0$, and layer $m$ is the discarded complement in $H_i$. Use $x_j$ for the layer components of $x\in H_i$.

Define the positive semidefinite operator $D_i$ on $E_i$ by making it zero on layer zero and $\sqrt{h_{i,j}}I$ on retained layers $j>0$. It is essential that the zeroth layer be exempt. For $x\in E_i$, write $h=\|D_i x\|^2$. Then
$$
 \|D_{i+1}F_{i+1} C_i x\|^2+2\|(I-F_{i+1}) C_i x\|^2
 \ \le\ \alpha_i q_i\big(h+h_{i,0}\|x_0\|^2\big). \tag{16}
$$

Indeed the left side is at most $\sum_{j=0}^m h_{i+1,j}\|(C_i x)_j\|^2$. For every threshold $p$ the tail from layer $p$ of $C_i x$ depends only on input layers $j\ge p-1$, by the forward recursion. Its squared norm is therefore at most $q_i q_{i+1}\sum_{j\ge p-1}\|x_j\|^2$. Write the increasing weights as sums of their nonnegative increments starting from zero. Applying this tail estimate to each increment bounds the weighted sum by
$$
 q_i q_{i+1}\sum_{j=0}^{m-1}h_{i+1,j+1}\|x_j\|^2
 =\alpha_i q_i\sum_{j=0}^{m-1}h_{i,j}\|x_j\|^2,
$$
as required, even when some $q_i$ vanish.

## Shared auxiliary directions

Restrict the domain at $i$ to $E_{i-1}\oplus E_i\oplus\operatorname{span}\{f_i\}$ and put
$$
 J_i(l,r,f)=U_i T_i(l,r,f)\ \oplus\ [D_{i-1}l]_{i-1}+[D_i r]_i ,
$$
where the two auxiliary terms are in mutually orthogonal edge slots, one copy of each $E_i$ shared by both endpoints. The $J_i$ are injective. Their ranges are orthogonal two steps apart. Take the new projections onto these ranges in their joint span, of dimension at most $5+20m$. Local input vectors are measured by the norms of their images. On the chosen tuple all auxiliary terms vanish. Thus the quotient of the squared norm of the sum by the sum of squared norms still equals $\lambda$. The new top eigenvalue is at least $\lambda$ by this Gram test.
