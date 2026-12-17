# Cancelling the loop

Write $O=\sum_{j\ {\rm odd}}(v_j,v_{j+3})$, $E=\sum_{j\ {\rm even}}(v_j,v_{j+1})$. For the mixed term in [the folding argument](fold.md),
$$
 2E-C=2(\lambda-1)O. \tag{11}
$$
To see this, let $k$ be even, $i=k\bmod5$. Then $v_k=A_{i-1}A_i A_{i+1}u$. In the pairing against $v_k$, one can replace $r_{k+2}$ by $-A_{i+3}A_{i+2}A_{i+3}u$ by expanding $Q_{i+2}$: $A_{i-1}$ kills both $A_{i+2}$ and $A_{i+1}$. Hence
$$
 \begin{aligned}
 (v_k,v_{k+1}-r_{k+2})
 &=(v_k,A_{i+3}A_{i+2}(A_{i+1}+A_{i+3})u)\\
 &=(\lambda-1)(v_k,A_{i+3}A_{i+2}u).
 \end{aligned}
$$
We used $A_{i+2}Su=\lambda A_{i+2}u$. Summed over even $k$, the last pairings are $O$: both are the real expectation summed over all five paths of four forward steps in chord order, up to reversal. Explicitly, from the definition of $O$,
$$
 O=\sum_i(u,A_i A_{i+1} A_{i+2} A_{i+3} A_{i+4}u).
$$
Reflection $i\mapsto-i$ takes even terms to odd terms by $j\mapsto -j-1$ and reverses the path. Thus the other half of $2E-C$ gives the same sum, proving (11).

## The length-five loop

For $\xi=(A_i u)_i$ we have $\|\xi\|^2=\lambda$, $O=(\xi,X^4\xi)$ and $E=(\xi,X^5\xi)$ for the cyclic shift $X$ in the [cubic argument](cubic.md). Indeed $v_k,v_{k+1}$ for even $k$ give a path returning to its starting site, in reverse order. We claim
$$
 \|X^5\|\le N^{3/2}. \tag{12}
$$
Each diagonal block is the restriction of $A_i A_{i+1} A_{i+2} A_{i+3} A_{i+4} A_i$. Split at $A_{i+2}$, keeping that projection in both factors. The first three projections have product norm at most $b=\min(\tau_i,\tau_{i+1})$ by writing the product using the commutator at either end. The four remaining projections have product norm at most $\tau_{i+2}\tau_{i+4}\le N$. This product of scores is also at most $N^2/b^2$, using the crossings of $i+2$ with $i$ and of $i+4$ with $i+1$. Thus the block norm is at most $\min(bN,N^2/b)\le N^{3/2}$.

Set $\ell=\lambda-1$. The equation $(X+X^*)\xi=\ell\xi$ gives
$$
 \ell O-E=(X\xi,X^3 X\xi)=(X^*\xi,X^3 X^*\xi)
 \le N\lambda/2 .
$$
Indeed $\|X^3\|\le M\le N$ and $X^*X+XX^*\le I$ by $A_{i-1}+A_{i+1}\le I$. Use the smaller of the two squared norms. Also $2O\le NP$ by the odd pairing in (4), using $\tau_j\tau_{j+3}\le N$.
