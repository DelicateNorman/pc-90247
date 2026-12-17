# Controlling every new singular value

Use the [new ranges](forward.md) at sites $i,i+1$. Suppose $t_i<1/2$ and suppress $i$, writing primes for site $i+1$. The overlap singular values are those of orthogonal projection from the left range to the right. Put $p=\dim E_i$.

On the codimension-$p$ left subspace $r=0$ there is no shared slot with the right site. Also $T(l,0,f)$ is orthogonal to $L H$. Thus the original low singular bound and the fact that auxiliary coordinates only increase norms give overlap at most $\sqrt{1-a^2}$ with any right unit vector, for normalized inputs. At most $p$ singular values can exceed this bound.

For the other min-max test, use the $p$-dimensional left subspace with inputs $(0,x,0)$ and the right partners $(x,F' Cx,0)$. The latter map is injective. Write
$$
 y=(I-F')Cx,\quad h=\|D x\|^2,\qquad h'=\|D'F' Cx\|^2 .
$$
The right original coordinate is $R x-L' y$. Thus the two squared norms $d,e$ and real inner product $n$ satisfy
$$
 \begin{aligned}
 d&=\|x\|^2+h,\qquad e=d-\|y\|^2+h',\\
 n&=\langle x,Bx\rangle-\operatorname{Re}\langle C Bx,y\rangle+h .
 \end{aligned}
$$
Here $L'^*R=C$, $X^*L=R B$, and the shared slot contributes $h$ to all three quantities.

Write $B=aI+P$, $0\le P\le(1-a)I$. Completing the square in $P^{1/2}x$ gives
$$
 2\langle x,Px\rangle-2\operatorname{Re}\langle C P x,y\rangle
 \ge-\tfrac12\|P^{1/2}C^*y\|^2\ge-\tfrac{1-a}{2}\|y\|^2.
$$
Consequently
$$
 \begin{aligned}
 2n-a(d+e)
 &\ge 2(1-a)h-a h'-\tfrac{1+a}{2}\|y\|^2\\
 &\ge 2(1-a)h-a(h'+2\|y\|^2)\\
 &\ge -2(1-a)h_{i,0}\|x_0\|^2 ,
 \end{aligned}
$$
by (16), since $a\alpha q=2(1-a)$. There is no need to control any off-diagonal layers of $B$.

Since $d+e\ge\|x_0\|^2$ and $h_{i,0}<1/2$, we have $n\ge(a-2(1-a)h_{i,0})\sqrt{de}$, the coefficient being positive. By min-max all first $p$ singular values are at least that coefficient, vacuously if $p=0$.


The score polynomial $\sigma^2(1-\sigma^2)$ is bounded by $t_i^2$ on the original low and high intervals and has absolute derivative at most two on $[0,1]$. Thus
$$
 \widetilde t_i^2\le t_i^2+4(1-a)h_{i,0}
 \le (1+5h_{i,0}) t_i^2\le(1+25\cdot10^{-k})t_i^2 ,
$$
using $5a^2(1+a)\ge4$. This includes $a=1$. For $t_i=1/2$ the conclusion is automatic. Hence $\widetilde M\le(1+25\cdot10^{-k})M$, proving (14) since the new excess is at least the old one.
