# Crossing scores in the KCBS pentagon

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)

For [Physics Commons PC-90247](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90247). Partial solution for review.

Let $P_i$ be five orthogonal projections on a common nonzero finite-dimensional complex Hilbert space, with $P_iP_{i+1}=0$ cyclically. Use operator norms throughout. Write
$$
 \lambda=\lambda_{\max}\left(\sum_iP_i\right),\quad V=\lambda-2,\quad
 T_i=\|[P_i,P_{i+2}]\|,\quad M=\max_i T_iT_{i+1}.
$$
The question asks for the least constant $C_*$ such that $V\le C_*M$ always. The scores measure changes of binary measurement records under order reversal. The crossing rule in $M$ matters: only pairs of disjoint edges in the cycle of diagonals are allowed.

## Results

1. For all dimensions and ranks, if $V>0$ then
   $$
    V\lambda(\lambda-1)^2\le 2 K M,\qquad
    K=\frac{16387368973}{5781443850}<2.8345 .
   $$
   Thus $C_*\le K$, improving the bound 6 in our proposal. This includes the implication $M=0\Rightarrow V\le0$.
2. Independently $M\ge F(V)$ for $V>0$, for the explicit cubic in the [block shift argument](cubic.md). Equality holds at maximum excess. For instance $V\ge0.05668$ forces $V<2M$.
3. The sharp coefficient is one whenever two projections at physical distance two have rank one. This implies $V\le M$ for **all dimensions up to five**. Positive equality forces a reducing symmetric qutrit. See the [rank-one overlap bound](channel.md) and [dimension argument](five.md). We also retain the independent [resolvent proof](rays.md) under an additional codimension condition.

The first proof combines a [signed cycle inequality](cycle.md), an [expansion](expansion.md) in ten directed products and a [joint estimate](estimate.md) using both parts of an orthogonal decomposition. The second and third proofs do not require the first. We leave the sharp universal value open. Both five-dimensional profiles singled out by Ma, $(2,2,1,2,1)$ and $(2,1,2,1,1)$, are covered.

## Sources and prior results

* [Wu, v2](https://arxiv.org/pdf/2611.24604v2), Theorems 1, 11 and Conjecture 2: measurement orders and the qutrit result.
* [yinghuochong](https://github.com/kadeee0711/research-notes/blob/be8054fc7e0cb858f7eae83d0d854ee9229ac65c/quantum-information/2026-11-wu-kcbs-pentagon-counterexample/main.pdf), Theorem 1 and §4 item 4: counterexample to coefficient one and question about the best constant.
* [Ma](https://github.com/giugame/kcbs-pentagon-commutator-bound/blob/d1f1ec09959988cb5891472cf7ea39c4bbcc7708/paper/main.pdf), Lemmas 1–3, Theorems A–C and §7: chord Gram matrices, the all-ray theorem, dimension four, sufficient conditions and the five-dimensional cases.
* [Our proposal #2448](https://github.com/OpenRSI-Foundation/physics-commons/issues/2448) and [accompanying notes](https://github.com/DelicateNorman/pc-open-questions-20261216/tree/5e6ff8a565721144855a262002d9c40c64c89adf/pentagon): $1.06787183<C_*\le6$. We reuse the directed expansion and refine its treatment of the residual cycle.
