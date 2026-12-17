# Expansion in directed products

Use the real pairing $(x,y)=\operatorname{Re}\langle x,y\rangle$ as in (1); complex inner products are linear in the second variable.

Use chord order $A_i=P_{2i}$, $t_i=\|[A_i,A_{i+1}]\|$ (operator norm), with indices modulo five. Then $A_i A_{i+2}=0$ and $M=\max_i t_i t_{i+2}$ because $2(i+2)=2i-1\bmod 5$. Set $S=\sum_i A_i$, $D=S-2I$, $\lambda=\lambda_{\max}(S)$. It suffices to consider $\lambda>2$. For a unit top eigenvector $u$, write $a_i=\|A_i u\|$, so $\sum a_i^2=\lambda$. For $s=\pm1$ let
$$
 x_i^s=A_i A_{i+s}u,\quad
 Q_i=I-A_{i-1}-A_{i+1},\quad
 d_i^s=Q_i x_i^s,\quad p_i^s=A_{i-s} x_i^s,\quad
 e_i^s=d_i^s+p_i^s=(I-A_{i+s})x_i^s .
$$
The two parts are orthogonal since $A_{i-1}A_{i+1}=0$. Write $t(i,s)=\|[A_i,A_{i+s}]\|$. The commutators give
$$
 \|e_i^s\|\le t(i,s)a_{i+s},\qquad
 \|p_i^s\|\le t(i,-s)a_{i+s}. \tag{2}
$$
Indeed $e_i^s=[A_i,A_{i+s}]A_{i+s}u$, and $p_i^s=[A_{i-s},A_i]A_{i+s}u$.

Use the sum of directed products $z=\sum_{i,s}x_i^s=(S^2-S)u=\lambda(\lambda-1)u$. As in the original proposal, expand $(z,Dz)$ using
$$
 A_i D A_i=-A_i Q_i A_i,\qquad A_i D A_{i+1}=0,\qquad
 A_i D A_{i+2}=A_i A_{i+1} A_{i+2}.
$$

These follow by expansion. The same-site contribution is $-\sum_i\|d_i^++d_i^-\|^2$. At sites $i,i+2$, each entry $h_i^{sv}=(x_i^s,Dx_{i+2}^v)$ equals $(x_i^s,A_{i+1}x_{i+2}^v)$. It is counted twice in the quadratic form. Explicitly,
$$
 \begin{aligned}
 h_i^{++}&=-(e_i^+,d_{i+2}^+),&
 h_i^{--}&=-(d_i^-,e_{i+2}^-),\\
 h_i^{-+}&=(p_i^-,p_{i+2}^+),&
 h_i^{+-}&=(p_i^+,p_{i+2}^-)-(d_i^+,d_{i+2}^-).
 \end{aligned} \tag{3}
$$
For equal signs, expanding the complements gives $h_i^{ss}=-(e_i^s,e_{i+2}^s)$ since the two subtracted projections are orthogonal and only the common neighbor contributes. For $++$ the projection $p_{i+2}^+$ lies in $A_{i+1}$, perpendicular to $e_i^+$; for $--$ remove $p_i^-$ instead. For $-+$ insert $A_{i+1}$ on both sides. For $+-$ expand $(Q_i x_i^+,Q_{i+2}x_{i+2}^-)$: the common neighbor contributes $-h_i^{+-}$ and the surviving outer product gives $(p_i^+,p_{i+2}^-)$.
