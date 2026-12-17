# Crossing scores in the KCBS pentagon

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)

For [Physics Commons PC-90247](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90247). Prescribed-gap solution for review.

Let $P_i$ be five orthogonal projections on a common nonzero finite-dimensional complex Hilbert space, with $P_iP_{i+1}=0$ cyclically. Use operator norms throughout. Write
$$
 \lambda=\lambda_{\max}\left(\sum_iP_i\right),\quad V=\lambda-2,\quad
 T_i=\|[P_i,P_{i+2}]\|,\quad M=\max_i T_iT_{i+1}.
$$
The question asks for the least constant $C_*$ such that $V\le C_*M$ always. The scores measure changes of binary measurement records under order reversal. The crossing rule in $M$ matters: only pairs of disjoint edges in the cycle of diagonals are allowed.

## Results

Write $C(n)$ for the dimension-$n$ optimum. For any integer $k\ge1$ set $n=5+100k$. We prove
$$
 C(n)\le C_*\le (1+25\cdot 10^{-k})C(n).
$$
This answers the prescribed-gap alternative. Our [reduction](reduction.md) builds on Denis Titov [#2538](https://github.com/OpenRSI-Foundation/physics-commons/issues/2538), reducing dimension from polynomial to logarithmic in the inverse gap. See [decay](decay.md), [construction](forward.md), [score control](relative.md) and [algorithm](decisions.md). We give no closed form and claim no practical runtime.

## Explicit bounds and special cases

1. For all dimensions and ranks, $V>0$ implies $V<1.894 M$, so $C_*\le1.894$. In particular $M=0$ implies $V\le0$. We improve on the bound 6 in our proposal and on the bound 2.8345 in the first version of this solution.
2. Independently $M\ge F(V)$ for $V>0$, for the explicit cubic in the [block shift argument](cubic.md). Equality holds at maximum excess. For instance $V\ge0.1$ forces $V<1.404 M$.
3. The sharp coefficient is one with **any two rank-one projections**, and for **all dimensions up to five**. Positive equality forces a reducing symmetric qutrit. See the [rank-one overlap bound](channel.md), [dimension argument](five.md) and [extension](exclusions.md). We retain the independent [resolvent proof](rays.md) under an additional codimension condition.

For 1.894 read the [expansion](expansion.md), [regrouping through (4)](estimate.md), definition of the [block shift](cubic.md), then [folding](fold.md), [loop cancellation](cancel.md) and [constant](constant.md). The [signed cycle inequality](cycle.md) is needed only for the earlier estimate.

## Sources and prior results

* [Wu, v2](https://arxiv.org/pdf/2611.24604v2), Theorems 1, 11 and Conjecture 2: measurement orders and the qutrit result.
* [yinghuochong](https://github.com/kadeee0711/research-notes/blob/be8054fc7e0cb858f7eae83d0d854ee9229ac65c/quantum-information/2026-11-wu-kcbs-pentagon-counterexample/main.pdf), Theorem 1 and §4 item 4: counterexample to coefficient one and question about the best constant.
* [Ma](https://github.com/giugame/kcbs-pentagon-commutator-bound/blob/d1f1ec09959988cb5891472cf7ea39c4bbcc7708/paper/main.pdf), Lemmas 1–3, Theorems A–C and §7: chord Gram matrices, the all-ray theorem, dimension four, sufficient conditions and the five-dimensional cases.
* [Our proposal #2448](https://github.com/OpenRSI-Foundation/physics-commons/issues/2448) and [accompanying notes](https://github.com/DelicateNorman/pc-open-questions-20261216/tree/5e6ff8a565721144855a262002d9c40c64c89adf/pentagon): $1.06787183<C_*\le6$. We reuse the directed expansion and refine its treatment of the residual cycle.
