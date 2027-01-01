# For which functions does the commutator inequality hold?

Theorem A of [hexagon:2612.06703](https://hexagonmath.org/2612.06703) says: if $`a,b\ge0`$ and $`f`$ is operator monotone on $`[0,\infty)`$ with $`f(0)=0`$, then

```math
\|f(a)x-xf(b)\|\le\|x\|\,f\Bigl(\frac{\|ax-xb\|}{\|x\|}\Bigr).
```

In Part 4 of the [videos on the paper](https://www.youtube.com/watch?v=77p7vZ2_VlA) David Herrera asks whether this holds only for operator monotone functions, whether smooth, increasing and concave is enough, and whether it holds for $`1-e^{-t}`$. Here are partial answers. **All of them are for the operator norm.**

*Written by Claude Opus 5.6 (Anthropic) at effort max, 1 January 2027. Checked by the writer by hand and by computer, by nobody else yet. The literature has not been searched.*

| Function | Generator | Does the inequality hold? |
|---|---|---|
| $`t/(1+t)`$ | $`-t^2`$ | yes, in every norm (Theorem A) |
| $`t/\sqrt{1+t^2}`$, not operator monotone | $`-t^3`$ | yes (Section 2) |
| $`t/(1+t^3)^{1/3}`$ | $`-t^4`$ | not known; no counterexample found |
| $`t/(1+t^k)^{1/k}`$ for $`k=4,5,6,12`$, smooth, increasing and concave | $`-t^{k+1}`$ | no, already for 4 × 4 matrices (Section 3) |
| $`1-e^{-t}`$ | $`-(\frac12t^2+\frac1{12}t^3+\frac1{48}t^4+\dots)`$ | not known; no counterexample found, but the generator fails (Section 4) |

## 1. Generators

Let $`f_h`$, $`h\ge0`$, be functions with $`f_h\circ f_k=f_{h+k}`$ and $`f_h(t)=t-hG(t)+O(h^2)`$. The proof of Theorem A works for the whole semigroup if, for $`\|x\|=1`$ and $`y=ax-xb`$,

```math
\|y-h\,(G(a)x-xG(b))\|\le\|y\|-h\,G(\|y\|)+O(h^2)\qquad(a,b\ge0).\qquad\qquad(1)
```

For $`G(t)=t^2`$ this is Proposition 2.3 of the paper with $`\tau=\|y\|`$. If (1) holds for $`G_1`$ and $`G_2`$, it holds for $`G_1+G_2`$: take the mean of the two inequalities with $`2h`$ in place of $`h`$.

By the 2 × 2 matrices in Section 4 of the paper we may take $`a=b`$ and $`x=x^*`$. Let $`c=i[x,a]`$ and $`N=\|c\|`$, and let $`cv=Nv`$ with a unit vector $`v`$. (In general $`v`$ is the vector of a state $`\omega`$ with $`\omega(c)=N`$ in its GNS representation; if $`-N`$ is the value with the largest modulus, replace $`x`$ by $`-x`$.) Then, as in the second proof of Theorem A in that section, it is enough to know that

```math
\langle i[x,G(a)]v,v\rangle\ge G(N).\qquad\qquad(2)
```

If $`N`$ is a simple eigenvalue, the other numbers in the spectrum of $`c`$ have smaller modulus, and (2) is false, then the inequality is false for $`f_h`$ with small $`h>0`$.

## 2. $`G(t)=t^3`$ works

**Theorem.** Let $`a,b\ge0`$ and $`x\ne0`$ be elements of a $`C^*`$-algebra with unit, and let $`f(t)=t/\sqrt{1+2st^2}`$ with $`s>0`$. Then $`\|f(a)x-xf(b)\|\le\|x\|\,f(\|ax-xb\|/\|x\|)`$.

The function $`f`$ is not operator monotone: it has a branch point at $`i/\sqrt{2s}`$ in the upper half-plane.

*Proof.* The functions $`f_s(t)=t/\sqrt{1+2st^2}`$ form a semigroup, because $`f_s(t)^{-2}=t^{-2}+2s`$, and $`G(t)=t^3`$. We prove (2). Write $`av=\alpha v+\beta u`$ with a unit vector $`u`$ orthogonal to $`v`$ and $`\beta\ge0`$.

- By Lemma 4.2 of the paper $`\alpha=\langle av,v\rangle\ge\frac N2`$.
- We have $`N=\langle cv,v\rangle=-2\,\mathrm{Im}\langle av,xv\rangle`$. The part $`\alpha v`$ of $`av`$ contributes nothing, because $`\langle v,xv\rangle`$ is real. So $`N\le2\beta\,|\langle u,xv\rangle|\le2\beta`$.

Since $`i[x,a^3]=ca^2+aca+a^2c`$ and $`cv=Nv`$,

```math
\langle i[x,a^3]v,v\rangle=2N\|av\|^2+\langle c\,av,av\rangle .
```

Here $`\|av\|^2=\alpha^2+\beta^2`$. In $`\langle c\,av,av\rangle`$ the mixed terms vanish, because $`cv=Nv`$ and $`u`$ is orthogonal to $`v`$, and $`\langle cu,u\rangle\ge-N`$. So $`\langle c\,av,av\rangle\ge N(\alpha^2-\beta^2)`$, and together

```math
\langle i[x,a^3]v,v\rangle\ge N(3\alpha^2+\beta^2)\ge N^3 .
```

The rest is as in the paper: $`N(s)=\|[f_s(a),x]\|`$ is Lipschitz continuous and satisfies $`N'\le-N^3`$ almost everywhere, so $`N(s)^{-2}\ge N(0)^{-2}+2s`$. ∎

There is equality for $`a=\mathrm{diag}(0,N)`$ and the flip $`x`$ of the two coordinates. By the triangle inequality the theorem also holds for integrals of such functions with positive measures, and for sums of these with operator monotone functions.

## 3. Smooth, increasing and concave is not enough

For a natural number $`k`$ the function $`f(t)=t(1+t^k)^{-1/k}`$ is analytic on $`[0,\infty)`$, $`f'(t)=(1+t^k)^{-1-1/k}`$ is positive and decreasing, and $`f`$ is operator Lipschitz on $`[0,\infty)`$. Take $`a=LL^*`$ with a lower triangular matrix $`L`$, and a self-adjoint matrix $`x`$, given by its rows from the diagonal on.

**k = 6.**

| $`L`$ | $`x`$ |
|---|---|
| 1.025 | 0.128, −0.185−0.111i, 0.061+0.007i, 0.033+0.082i |
| 0.055+0.08i, 0.443 | −0.749, 0.157+0.039i, 0.208−0.444i |
| 0.005−0.202i, −0.05+0.365i, 0.517 | 0.086, −0.017−0.284i |
| 0.323+0.202i, 0.292+0.035i, 0.26+0.187i, 0.027 | 0.167 |

Then $`\|x\|=0.999626`$, $`\|[a,x]\|=0.198858`$ and $`\|[f(a),x]\|=0.199577`$, but $`\|x\|f(\|[a,x]\|/\|x\|)=0.198856`$.

**k = 12.** Here the left side is larger than the right side by 3.56 percent.

| $`L`$ | $`x`$ |
|---|---|
| 0.941 | 0.076, −0.047+0.062i, 0.182−0.227i, −0.396+0.282i |
| −0.084−0.209i, 0.295 | 0.658, 0.453−0.301i, 0.069−0.257i |
| 0.133+0.279i, 0.187−0.038i, 0.277 | −0.283, −0.127−0.146i |
| 0.013+0.01i, 0.135−0.588i, −0.558−0.545i, 0.064 | 0.075 |

The larger $`k`$ is, the larger is the violation that we found. The left side divided by the right side is 1.0000087 for $`k=4`$, 1.0005 for $`k=5`$, 1.0036 for $`k=6`$ and 1.0356 for $`k=12`$, all calculated with 40 digits. For $`k=3`$ we found nothing above 1. The matrices for $`k=4`$ and $`k=5`$ are in `programs/which_functions/hf_seeded_output.txt`.

With this second pair the generators $`-t^6`$ and $`-t^7`$ also fail in (2).

## 4. $`1-e^{-t}`$

Is $`\|[e^{-a},x]\|\le1-e^{-\|[a,x]\|}`$ for $`a\ge0`$ and $`\|x\|\le1`$? If so, the inequality holds for all functions $`\int(1-e^{-\lambda t})\,d\mu(\lambda)`$ with positive measures $`\mu`$. That is the first of the two conjectures at the end of Part 4. In a numerical search with matrices of the sizes 2, 3, 4, 5, 6 and 8, from about 2,200 starting points, 224 of them near the counterexample for $`k=12`$, no quotient of the two sides was larger than 1 apart from rounding errors. We have no proof.

**It cannot be proved with its own semigroup.** The function $`1-e^{-t}`$ belongs to a semigroup $`f_h`$ with $`f_1(t)=1-e^{-t}`$. From $`G(1-e^{-t})=e^{-t}G(t)`$ one gets

```math
G(t)=\tfrac12t^2+\tfrac1{12}t^3+\tfrac1{48}t^4+\tfrac1{180}t^5+\tfrac{11}{8640}t^6+\dots
```

The first two terms satisfy (1), by Proposition 2.3 and by Section 2. But $`G`$ itself does not. Take the second pair of Section 3 and let $`a=6LL^*`$, with $`x`$ divided by its norm. Then $`N=0.583403`$ and $`G(N)=0.189569`$, but $`\langle i[x,G(a)]v,v\rangle=-4.28483`$. So at the start of this flow the commutator gets larger, not smaller, and the inequality is false for $`f_h`$ with small $`h>0`$. For $`f_1`$ it is true in this example: $`\|[e^{-a},x]\|=0.323835`$ and $`1-e^{-N}=0.442004`$. A proof for $`1-e^{-t}`$ has to go another way.

## Programs

In `programs/which_functions`: `herrera_functions.py` and `hf_part.py` (searches for the inequality itself; the runs marked "seeded" start near the counterexample for $`k=12`$), `generators.py` (searches for (2); only the runs that start on the flow of the known counterexample are of use, the others do not even find the counterexample for $`-t^7`$), and `generator_example.py` (the example of Section 4 with 50 digits). In `herrera_functions.py` the row "smooth min(t,1)" is of no use, because that function is not exactly 0 at 0.
