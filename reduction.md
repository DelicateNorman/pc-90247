# Logarithmic dimension for prescribed gaps

Let $C(n)$ be the least valid coefficient at dimension $n$; padding by zero includes all smaller dimensions. For integers $k\ge1$, put $n=5+100k$. We prove
$$
 C(n)\le C_*\le (1+25\cdot10^{-k})C(n). \tag{14}
$$
See [decisions](decisions.md) for the finite algorithm. This is an answer by the prescribed-gap criterion, not a closed form.

**Prior work.** Denis Titov [#2538](https://github.com/OpenRSI-Foundation/physics-commons/issues/2538), [§§3–6](https://github.com/DTitovAI/physics-commons-research/blob/8365612166b9c94ab75af2d95e01679254f8facd/pc-90247-pentagon/proof.md), already proposed a finite characterization with a polynomial dimension bound in the inverse gap. We build on his high singular spaces, orthogonal coordinates, shared auxiliary slots and two min-max tests. The new step is to **propagate only forward** and penalize escape with extra norm on the auxiliary slots. No cosine taper, backward propagation or iteration of the singular matrices is needed. This reduces exponential dimension growth in the number of layers to linear. We include a full argument.

Assume $V>0$. By [the cubic argument](cubic.md), $V\le\sqrt5-2$. For $M\ge 2/9$,
$$
 V/M\le 9(\sqrt5-2)/2<1.06787183<C(10)
$$
by the [earlier lower witness](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/5e6ff8a565721144855a262002d9c40c64c89adf/pentagon/construction.md). Thus take $M<2/9$. Our goal is to preserve $V$ from below and increase each **squared** score by at most the relative factor in (14).

## Coordinates

Take isometries $U_i:K_i\to\operatorname{ran}A_i$ and set $X_i=U_i^*U_{i+1}$. As in Ma's Lemma 1,
$$
 t_i^2=\max_{\sigma\in\operatorname{sv}(X_i)}\sigma^2(1-\sigma^2).
$$

Indeed the commutator norm is the norm of the off-diagonal block of $A_{i+1}$ across $A_i$. By idempotence its square is the norm of $X_i X_i^*-(X_i X_i^*)^2$. Put
$$
 a_i=\sqrt{(1+\sqrt{1-4t_i^2})/2},\quad q_i=(1-a_i^2)/a_i^2,\quad \alpha_i=2a_i/(1+a_i).
$$
For $t_i<1/2$ take singular isometries $L_i:H_i\to K_i$, $R_i:H_i\to K_{i+1}$ for the values at least $a_i$, with
$$
 X_iR_i=L_i B_i,\quad X_i^*L_i=R_iB_i,\quad a_i I\le B_i\le I.
$$
Other values are at most $\sqrt{1-a_i^2}$. For $t_i=1/2$ take $H_i=0$; the new score cannot exceed the original in that case.

Let $C_i=L_{i+1}^* R_i$. Then $\|C_i\|^2\le q_i q_{i+1}$: the ranges of $U_i L_i$ and $U_{i+2}R_{i+1}$ are orthogonal. Their cross Gram through $A_{i+1}$ is $B_i C_i^* B_{i+1}$, cancelled by the cross Gram through its complement of norm at most $\sqrt{(1-a_i^2)(1-a_{i+1}^2)}$. In particular $\|C_i\|<1$, including empty spaces.


Use coordinates on $K_i$ given by
$$
 T_i(l,r,f)=(I-L_i L_i^*)R_{i-1}l+L_i r+f
$$
where $l\in H_{i-1}$, $r\in H_i$ and $f$ is perpendicular to both incident singular spaces. They are invertible: the three images are orthogonal and the first map has Gram $I-C_{i-1}^*C_{i-1}>0$. In particular $T_{i+1}(r,C_i r,0)=R_i r$. No uniform conditioning is required.
