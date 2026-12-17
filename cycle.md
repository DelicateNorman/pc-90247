# A signed ten-cycle inequality

All indices here are modulo 10. In a real or complex Hilbert space use the real inner product $(x,y)=\operatorname{Re}\langle x,y\rangle$. For any ten vectors $r_j$ we claim
$$
 -\sum_j \|r_j\|^2-2\sum_j (r_j,r_{j+1})
 \ \le\ \sum_j\big(\|r_j\|\|r_{j+2}\|+(r_j,r_{j+2})\big). \tag{1}
$$
In particular two nearly opposite vectors at distance two have very little allowance. Replacing their inner product by an absolute upper bound too early loses this feature.

First take real numbers $x_j$. Move everything to the right to get
$$
 F(x)=\sum_j \left(x_j^2+2x_j x_{j+1}+x_j x_{j+2}+|x_j x_{j+2}|\right).
$$
Whenever two successive entries have strictly opposite signs $\sigma,-\sigma$, subtract $m\sigma$ from $x_j$ and add it to $x_{j+1}$ with $m=\min(|x_j|,|x_{j+1}|)$. Write $x'$ for the result. The two squares and their nearest product keep their sum. All other changes give
$$
 F(x)-F(x')=m\left(
 |x_{j-2}|+\sigma x_{j-2}+|x_{j-1}|+\sigma x_{j-1}
 +|x_{j+2}|-\sigma x_{j+2}+|x_{j+3}|-\sigma x_{j+3}\right)\ge0 .
$$
Support strictly decreases. Once the operation stops every nearest product is nonnegative, and hence $F\ge0$. For vectors pass to their real span with the indicated inner product and sum the scalar inequalities in an orthonormal basis. Each sum of coordinatewise absolute products is at most the product of the two lengths. This proves (1).
