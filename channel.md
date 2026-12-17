# A cut at a rank-one overlap

We strengthen the dimension-five result and give an independent proof of the two-ray bound. Again use **chord order**, now $(L,U,W,R,Z)$, so projections two steps apart have zero product. In this section letters denote projections, and $\mathcal L,\mathcal U,\ldots$ denote their ranges. Assume $UW$ has rank one with norm $0<b<1$. Put
$$
 m=\|LUWR\|,\qquad g(b)=\frac{b^2}{1+b}.
$$
We claim that
$$
 V>0\quad\Longrightarrow\quad V\big(1-b^2+(1+b)V\big)\le m\le M . \tag{8}
$$
In particular $V\le M$ if $M\ge g(b)$, strictly if $M>g(b)$. This is a refinement of Ma's four-vertex comparison (Lemma 2). We include the details because the choice of parameter and the use of the **product** of commutators are essential here. The easy half of (8) follows from
$$
 LUWR=[L,U][W,R].
$$
On expansion the other three terms vanish by the two-step zeros. The two scores form a crossing pair.

## Comparing the two Schur complements

Let $G$ be the Gram operator of the sum map from the external direct sum of the five ranges to the ambient space. Then $G\ge0$ and its largest eigenvalue is $\lambda$. Group the endpoint, middle and omitted ranges in that order:
$$
 G-I=\begin{pmatrix}0&X&Y\\X^*&J&0\\Y^*&0&0\end{pmatrix},
 \quad X=\operatorname{diag}(L|_{\mathcal U},R|_{\mathcal W}),\quad
 J=\begin{pmatrix}0&B\\B^*&0\end{pmatrix},
 \quad B=U|_{\mathcal W}=b p q^* .
$$
Here $p\in\mathcal U$ and $q\in\mathcal W$ are unit vectors; the column $Y$ contains the projections of $\mathcal Z$ onto the endpoints.

Take $t=V>0$, $\ell=1+t$. The matrix $\ell I-(G-I)$ is positive semidefinite and singular. Eliminate the last two diagonal blocks of $G$ and of $\ell I-(G-I)$, which are invertible since $b<1$. We get
$$
 K_+= I-X(I+J)^{-1}X^*\ \succeq YY^*,
$$
$$
 K_-=\ell^2 I-\ell X(\ell I-J)^{-1}X^*\ \succeq YY^*,
 \qquad K_--YY^*\ \text{singular}.
$$
Thus $K_--K_+$ cannot be positive definite.

Write $s=b^2$, $D=(1-s)(\ell^2-s)>0$, $\alpha=\|Lp\|$, $\gamma=\|Rq\|$. In particular $m=b\alpha\gamma$. After scaling by $D/(\ell+1)$, the difference is $t D I$ off the two endpoint directions $Lp,Rq$. On these directions, normalized and taken in separate summands, it is
$$
 \begin{pmatrix}
 t(D+s\alpha^2)&-m(\ell-s)\\
 -m(\ell-s)&t(D+s\gamma^2)
 \end{pmatrix}.
$$
Indeed $(I+J)^{-1}-\ell(\ell I-J)^{-1}$ vanishes off the two middle directions, and has diagonal $st(\ell+1)/D$ and off-diagonal $-b(\ell-s)(\ell+1)/D$ there before multiplying by $D/(\ell+1)$.


If a direction is missing the difference is positive definite, impossible. The diagonal entries are positive, so the determinant is nonpositive. Consequently
$$
 t(D+b m)\le t\sqrt{(D+s\alpha^2)(D+s\gamma^2)}
 \le m(\ell-s),
$$
where the squared radical exceeds $(D+s\alpha\gamma)^2$ by $Ds(\alpha-\gamma)^2$. Cancel $\ell+b$ and $1-b$ in
$$
 t(1-b^2)(\ell-b)(\ell+b)\le m(\ell-b^2-tb)=m(1-b)(\ell+b)
$$
to obtain (8), since $(1+b)(\ell-b)=1-b^2+(1+b)t$. In particular the multiplier exceeds one whenever $V>g(b)$.
