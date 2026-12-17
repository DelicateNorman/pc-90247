# A universal coefficient below 1.9

Assume $V>0$ and use the [folding estimate](fold.md) and [loop identity](cancel.md). Let $d=5/4$, $k_0=\sqrt2$, $p=P/(2\lambda)\in[0,1]$, $a=1+(2-d)\ell$. By (4) and (11),
$$
 V\lambda^2\ell^2=R-2\sum_j(r_j,r_{j+\Delta_j})-dC+2aO+2(d-1)E .
$$
By (10), (12) and the two estimates of $O$,
$$
 \frac{V\lambda\ell^2}{2N}\le
 k_0(1-p)+\frac{d^2}{2k_0}p
 +a\min\left(p,\frac{1/2+\sqrt N}{\ell}\right)+(d-1)\sqrt N .
$$
The expression on the right increases up to the switch in the minimum and decreases thereafter, since $0<k_0-d^2/(2k_0)<a$. Evaluating at the switch gives an upper bound even if it exceeds one. Multiply by $2N$ and let $\varepsilon$ tend to zero, so $N\to M$. With $B=k_0-d^2/(2k_0)$, this gives
$$
 V\lambda\ell^2\le2M\left(k_0+
 \left(\frac{1-B}{\ell}+2-d\right)(1/2+\sqrt M)+(d-1)\sqrt M\right). \tag{13}
$$
This rules out $M=0$ and the parenthesis decreases with $\ell$ since $B=39\sqrt2/64<1$.

## Rational comparison

Set $c=947/500=1.894$, $z=\sqrt M$. If $V\ge cM$, then $\ell\ge L=1+cz^2$. By (13) and monotonicity we would have
$$
 c(1+L)L^3-2k_0L-2\big(1-B+(2-d)L\big)(1/2+z)-2(d-1)zL\le0.
$$
The left side expands to
$$
 \begin{aligned}
 c^5 z^8+5c^4z^6+9c^3z^4-2cz^3
 &+(7c^2-(2\sqrt2+3/4)c)z^2\\
 &+(39\sqrt2/32-4)z+2c-7/4-89\sqrt2/64.
 \end{aligned}
$$
Completing a square bounds $9c^3z^4-2cz^3$ below by $-z^2/(9c)$. With $1.41421<\sqrt2<1.41422$ the polynomial therefore exceeds
$$
 18.27 z^2-2.277 z+0.0713>0.
$$
Indeed $4(18.27)(0.0713)-(2.277)^2=207/8000$. This contradiction proves $V<1.894 M$ for every positive excess. Thus $C_*\le1.894$; this does not assert a strict gap at the supremum.
