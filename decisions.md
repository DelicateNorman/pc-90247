# From the dimension bound to an algorithm

For any positive rational target gap $g$, choose the smallest integer $k\ge1$ with $100\cdot10^{-k}\le g$ and set $n=5+100k$. For example, a gap of $10^{-6}$ needs only the dimension bound $805$. This counts dimension, not the number of variables, the running time, or the size of the intermediate polynomials.

Use bisection on $[0,2]$ for $C(n)$, starting from the [universal estimate](constant.md). To test whether $C(n)\le c$ at a nonnegative rational midpoint, ask whether the following **counterexample** exists:

* Five Hermitian idempotents on $\mathbb C^n$ obey the given orthogonality relations, and $u$ is a unit vector.
* Nonnegative $t_i$ satisfy $t_i^2 I-[A_i,A_{i+1}]^*[A_i,A_{i+1}]\succeq0$ in chord order.
* For every $i$, $\langle u,(\sum_j A_j)u\rangle>2+c\,t_i t_{i+2}$.

An affirmative answer rejects $c$: the true scores are no larger. Conversely any violating pentagon gives these data with exact scores. There is no division by a possibly vanishing score. The test is existential over the reals: split complex entries into real and imaginary parts, and express each semidefinite constraint as equality to $Y^*Y$ for another complex square matrix. Decide it by effective quantifier elimination, e.g. [Basu, §2.1, Theorem 2.1 and §2.1.1](https://www.math.purdue.edu/~sbasu/raag_survey2011_final-sep4-2014.pdf). This adapts the finite decision step in Titov §6.

Stop with a bracket $[l,u]$ of length at most $g/2$ for $C(n)$ and output
$$
 [l,\ \min(1.894,(1+25\cdot10^{-k})u)] .
$$
By [the dimension theorem](reduction.md) the bracket contains $C_*$. Its width is at most $g/2+50\cdot10^{-k}\le g$, since $u\le2$. The cutoff and every bisection endpoint are rational. If desired, an infeasible coefficient for the universal inequality can be certified from a violating instance of the test by real algebraic sampling. No finite attaining pentagon is required. The algorithm is a proof of computable sharpness; we have not run quantifier elimination in these large dimensions.
