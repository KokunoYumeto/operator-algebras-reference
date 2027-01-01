VERDICT on paper_v7.tex: CORRECT, and right as it stands. The signed proofread is PROOFREAD.md; one row for each statement is in check_events.tsv.
No error in the mathematics, no counterexample, no earlier proof with the constant 1.
All my changes are in this text; nothing is still open.
Text: paper_v7.tex, SHA-256 11d8d24fbf7f3612d4c1fbc523b974cc5cbc734e3b90565bfb7492d558807841
Earlier texts read: 8872b091... (18:00 UTC) and 9600786d... (the first one). Reader: Claude Opus 5.6 (Anthropic) at effort max; started 2026-12-23 17:40 UTC, this version 2026-12-23 18:23 UTC.

## 1. What was derived and what was followed

- Derived before the proof was read: Theorem A for the operator norm, Lemma 4.2, Theorem B, Proposition 5.3 (in the form of the first text). Derived later: Remark 2.4.
- Followed step by step: everything else, above all Section 2. My own attempt at the bimodule case (5.2) reached the reduction to one kernel identity and the case of norms at most 2N, which is now in Section 1.3 of the paper.
- Not followed: nothing.

## 2. How paper_v7.tex differs from my list

The credits to Birman, Koplienko and Solomyak have other words with the same content. The sentence on the author is a paragraph of its own. New are the special case in Section 1.3 and the letter epsilon in Corollary 4.3; both are right.

## 3. For a later revision only

In Section 1.3 "because 0 <= (1-t)^2 <= 1 on [0,2]" could say how: subtract 1/2 from both squares. The sentence is correct without it.

## 4. The changes I had asked for, with reasons (made against the text 8872b091...)

### Change 1. NEEDED (disagrees with its source). Section 1.2, second paragraph

Why: Loring and Vides, p. 5, (1.4), report Pedersen's factor 2/sqrt(pi) [Ped90, Lemma 6.2] for all commutators with 0<=a<=1 and ||x||<=1, not for small ones only. Only Herrera (p. 6) restricts it. I repeated the argument by hand: the Taylor splitting at order N gives p_N(1+N delta) with p_N = prod_{k<=N}(1-1/(2k)), and the smallest of these is below (2/sqrt(pi)) sqrt(delta) for every delta in (0,1]. So 1.128 of 1990 was better than 1.2408 of 1993 for all commutators, and the text should not say otherwise.

Old:

```latex
For small commutators
there is a better bound in \cite{Ped90}, with a factor near \(2/\sqrt\pi=1.128\ldots\) for the square root (see \cite[p.~5]{LV15} and \cite[p.~6]{Her23}).
```

New:

```latex
An earlier article of Pedersen has the better factor
\(2/\sqrt\pi=1.128\ldots\) for the square root \cite[Lemma~6.2]{Ped90}. We have not seen it either and quote it after \cite[p.~5]{LV15}, where the inequality is stated for \(0\le a\le1\) and \(\|x\|\le1\); this is no restriction, because both sides scale in the same way.
(In \cite[p.~6]{Her23} the factor is quoted for small commutators only.)
```

### Change 2a. NEEDED (credit). Section 1.4, after Theorem B

Why: The case x=1, all p>=1, M=B(H) is contained in the theorem of Birman, Koplienko and Solomyak of 1975: |||h^r-k^r||| <= ||| |h-k|^r ||| for all fully symmetric norms, 0<r<1 (read in the introduction of Ricard 2018, arXiv:1805.05677, p. 1; the Russian article itself I have not seen). It is twelve years older than Kittaneh's result.

Old:

```latex
For \(x=1\), \(p=1\) and \(M=B(H)\) this is the inequality of Powers and St\o rmer
\cite[Lemma~4.1]{PS70}, and Kittaneh extended it to all \(p\ge1\) (see \cite[p.~434]{KK87}).
```

New:

```latex
For \(x=1\), \(p=1\) and \(M=B(H)\) this is the inequality of Powers and St\o rmer
\cite[Lemma~4.1]{PS70}. For \(x=1\) and all \(p\ge1\) it is contained in a theorem of Birman, Koplienko and Solomyak on fractional powers \cite{BKS75} (quoted after \cite[Section~1]{Ric18}), and Kittaneh proved it too (see \cite[p.~434]{KK87}).
```

### Change 2b. NEEDED (credit). Section 1.2, end of the third paragraph

Why: Same source: Ando extended the theorem of Birman, Koplienko and Solomyak from the powers to all operator monotone functions.

Old:

```latex
\cite{And88} proved \eqref{e:her0} for \(x=1\) and all unitarily invariant norms.
```

New:

```latex
\cite{And88} proved \eqref{e:her0} for \(x=1\) and all unitarily invariant norms, which Birman, Koplienko and Solomyak \cite{BKS75} had done for the powers.
```

### Change 3. NEEDED (house page, section 6). Section 1.4, last sentence

Why: The house page asks that it is said once that no human has checked the paper. It is not said anywhere now.

Old:

```latex
the method of \cite{Her23}, cannot give the factor~\(1\).
```

New:

```latex
the method of \cite{Her23}, cannot give the factor~\(1\). The paper was written by an AI system, and no human has checked it.
```

### Change 4. NEEDED (house page, section 3). Section 6.1

Why: A computation must say what was computed and where the code is. The new sentence describes my own search, which goes further than the one in the text; the program and its output are in checks/ancillary and have to be uploaded with the paper. If no ancillary file is wanted, the old sentence should simply be deleted; nothing depends on it.

Old:

```latex
We looked for counterexamples with \(f(t)=\frac t{1+t}\) for the sums of the \(m\) largest singular values and for matrices of the sizes
\(3\) and \(4\), by numerical optimization on several scales, and found none.
```

New:

```latex
We looked for counterexamples with \(f(t)=\frac t{1+t}\). For matrices of the sizes \(n=3,4,5,6\) and the sums of the \(m\) largest singular values, \(2\le m\le n\), we maximized the quotient of the two sides of \eqref{e:her0} numerically, each time from \(1250\) random starting points on several scales. No quotient exceeded \(1\) by more than the rounding errors. The program is the ancillary file \texttt{search\_conjecture\_1\_8.py}.
```

### Change 5. CREDIT. Section 1.2, start of the third paragraph

Why: Boyadzhiev, p. 522: "We have come to this result independently" (of Haagerup).

Old:

```latex
For general \(f\), Boyadzhiev \cite{Boy90} proved inequalities of this kind with other constants for operators on Banach spaces.
```

New:

```latex
Boyadzhiev found the factor \(\frac{\sin\pi r}{\pi r(1-r)}\) independently of Haagerup \cite[p.~522]{Boy90}. For general \(f\) he proved inequalities of this kind with other constants for operators on Banach spaces.
```

### Change 6. CREDIT. Remark 5.1, end

Why: For x=1 the inequality of the remark is Araki's Theorem 4 (8), (5.10) on p. 327 (read in the article; he has a cyclic and separating vector).

Old:

```latex
with an explicit and optimal estimate.
```

New:

```latex
with an explicit and optimal estimate. For \(x=1\) the inequality is due to Araki \cite[Theorem~4\,(8)]{Ara74}, who states it for algebras with a cyclic and separating vector.
```

### Change 7. CREDIT. before Proposition 5.3

Why: For x=1 Proposition 5.3 follows in one line from Ando's theorem for the square root: s(a-b) is weakly majorized by s(a^2-b^2)^{1/2}, and an increasing convex function keeps this.

Old:

```latex
For matrices there is a version of Theorem~\ref{thm:B} for all unitarily invariant norms.
```

New:

```latex
For matrices there is a version of Theorem~\ref{thm:B} for all unitarily invariant norms. For \(x=1\) it follows from Ando's theorem \cite{And88}, because weak majorization of nonnegative sequences is preserved by squaring.
```

### Change 8. TONE AND PRECISION. Section 6.2, before Proposition 6.2

Why: The house page wants the point stated as mathematics. The new sentence also gives the exact scope: a constant added to f changes f(nu) but not the infimum, so f(0)=0 matters.

Old:

```latex
Both statements are false, by the following proposition.
```

New:

```latex
By the following proposition neither of them holds for a function \(f\) with \(f(0)=0\) that is not linear.
```

### Change 9a. PRECISION. Section 6.1, before Example 6.1

Why: The example refutes one definite inequality; the old sentence can be read as saying much more.

Old:

```latex
For single singular values there is no such inequality.
```

New:

```latex
For single singular values the inequality \(s_j(f(a)x-xf(b))\le f(s_j(ax-xb))\) does not hold in general.
```

### Change 9b. PRECISION. Example 6.1

Why: With the second polynomial the reader can check the example completely by hand (recomputed exactly, checks/example_6_1_polynomials.py).

Old:

```latex
while the smallest singular value of \([f(a),x]\) is \(0.0860\ldots\).
```

New:

```latex
while the characteristic polynomial of \(\ii[x,f(a)]\) is \(\lambda^3-\frac{194}{1089}\lambda+\frac{16}{1089}\), and the smallest singular value of \([f(a),x]\) is \(0.0860\ldots\).
```

### Change 10. PRECISION. Section 1.2, third paragraph

Why: "This conjecture" follows a sentence about another result. And Herrera states Conjecture 1.9 for compact operators on a Hilbert space, not for matrices only; Theorem A covers that (E = the operators of finite norm).

Old:

```latex
Theorem~\ref{thm:A} proves this conjecture.
```

New:

```latex
Theorem~\ref{thm:A} proves Conjecture~1.9, also for operators on an infinite-dimensional space, for which he states it.
```

### Change 11. LOCATOR. Section 1.4

Why: The exact place in the public PDF of the book (read there).

Old:

```latex
\cite[Section~6.3]{MT26}
```

New:

```latex
\cite[Theorem~6.3.6]{MT26}
```

### Change 12. NOTATION. Section 4, first sentence

Why: In Corollary 4.3 of the same section E is the energy.

Old:

```latex
In this section \(E=\cA\).
```

New:

```latex
In this section the bimodule is \(\cA\) itself.
```

### Change B1. BIBLIOGRAPHY. before [Arv77]

Why: for change 6 (volume, pages, DOI compared with Crossref)

Old:

```latex
\bibitem{Arv77}
```

New:

```latex
\bibitem{Ara74}
H. Araki, \emph{Some properties of modular conjugation operator of von Neumann algebras and a non-commutative Radon--Nikodym theorem with a chain rule}, Pacific J. Math. \textbf{50} (1974), no.~2, 309--354,
\href{https://doi.org/10.2140/pjm.1974.50.309}{doi:10.2140/pjm.1974.50.309}.

\bibitem{Arv77}
```

### Change B2. BIBLIOGRAPHY. before [Boy90]

Why: for change 2 (data from Math-Net.Ru, ivm6330)

Old:

```latex
\bibitem{Boy90}
```

New:

```latex
\bibitem{BKS75}
M. Sh. Birman, L. S. Koplienko and M. Z. Solomyak, \emph{Estimates of the spectrum of a difference of fractional powers of selfadjoint operators} (Russian), Izv. Vyssh. Uchebn. Zaved. Mat. 1975, no.~3, 3--10; English translation: Soviet Math. (Iz. VUZ) \textbf{19} (1975), no.~3, 1--6.

\bibitem{Boy90}
```

### Change B3. BIBLIOGRAPHY. before [Ter81]

Why: for change 2 (volume, pages, DOI compared with Crossref)

Old:

```latex
\bibitem{Ter81}
```

New:

```latex
\bibitem{Ric18}
\'E. Ricard, \emph{Fractional powers on noncommutative \(L_p\) for \(p<1\)}, Adv. Math. \textbf{333} (2018), 194--211,
\href{https://doi.org/10.1016/j.aim.2018.05.024}{doi:10.1016/j.aim.2018.05.024}, \href{https://arxiv.org/abs/1805.05677}{arXiv:1805.05677}.

\bibitem{Ter81}
```

## 5. My own attempts

### 5.1 My own attempt, written after the abstract and Sections 1.1 and 1.2 only

What I had been given. The abstract itself names the main tool (the function t -> omega(e^{itx} a e^{-itx}) is
positive, and Bernstein-Szego limits its derivative). So this attempt is not free of hints. What the abstract does
not say is how one gets from there to the inequality.

First attempt, f(t) = t/(1+t), state by state. Take 2x2 matrices to make x self-adjoint and a = b. Put
c = i[a,x], delta = ||c||. Then [f(a),x] = (1+a)^{-1}[a,x](1+a)^{-1}, so the claim is c <= delta/(1+delta) (1+a)^2,
and it would be enough that phi(c) <= delta/(1+delta) (1+phi(a))^2 for every state phi. With phi(c) = delta cos(theta)
Bernstein-Szego and positivity give phi(a) >= (delta/2)(1 - sin theta), so one would need
   (1 + (delta/2)(1 - sin theta))^2 >= (1+delta) cos theta.
As a quadratic in delta its discriminant is (1-sin)(1-cos)(1+sin) > 0 for 0 < theta < pi/2: FALSE for a range of
delta. (At theta = 0 it is true.) So the direct estimate for one state fails; only the norming states are good.

Second attempt, let the parameter move. R_s = (s+a)^{-1}, c_s = i[R_s,x], N(s) = ||c_s||. For a state phi with
phi(c_s) = N(s) (possible after x -> -x) Cauchy-Schwarz gives phi(c_s y) = phi(y c_s) = N(s) phi(y) for all y. The
function g(t) = phi(e^{itx} R_s e^{-itx}) lies between 0 and 1/s, g' is of exponential type <= 2 and bounded by N(s),
and |g'(0)| = N(s); so |g'(t)| >= N(s) cos 2t for |t| <= pi/4, and integrating to both sides
   N(s)/2 <= phi(R_s) <= 1/s - N(s)/2.                                                            (*)
Because dR_s/ds = -R_s^2, d/ds phi(c_s) = -phi(R_s c_s + c_s R_s) = -2 N(s) phi(R_s). N is locally Lipschitz, so at
almost every s N'(s) = -2N(s) phi(R_s) >= -2N/s + N^2. For M(s) = s^2 N(s) this reads M' >= M^2/s^2, that is
(-1/M)' >= 1/s^2; M(s) -> ||[a,x]|| = delta for s -> infinity. Hence 1/M(s) >= 1/delta + 1/s, that is
   ||[a(s+a)^{-1},x]|| = M(s)/s <= delta/(s+delta).
This is Theorem A for f(t) = t/(s+t); the integral representation f(t) = f(0) + beta t + int t/(s+t) dmu(s) gives it
for all operator monotone f, with equality carried over (the bound is itself f(delta) - f(0)).
Result: a complete proof of Theorem A of about half a page, given Bernstein-Szego. How far it gets: all the way.

What a counterexample would have to look like: a self-adjoint contraction x and a vector xi with i[a,x] xi close to
delta xi, while <a xi,xi> is clearly smaller than delta/2; or the same for one of the resolvents R_s. (*) excludes that
for every s. So a counterexample would have to come from an error in Bernstein-Szego or in the a.e. derivative.

### 5.2 My own attempt on the NEW Theorem A (trace norm, and normed bimodules), written at 18:01 UTC (clock), before reading the new text
What I had been told by the session that leads the work: that the statement is now for every normed bimodule, and a list of places to look at
("scaling to tau = 1", "two polynomial identities", "N' <= -N^2"). I had not opened the new paper.tex.

Reduction. As before it is enough to treat f_s(t) = t/(1+st), N(s) = |||[f_s(a),x]|||, |||x||| = 1, and to show N' <= -N^2. In the trace norm the
state is replaced by a norming functional z of c = i[x,a], and the orbit e^{itx} a e^{-itx} is of no use, because it is not linear in x and
sees the operator norm of x. What is linear in x is the pair of actions of a from the left and from the right. So I look for Schur multipliers
(kernels in alpha, beta >= 0, the spectral values of a on the left and of a (or b) on the right). With tau = N it is enough to have
     ac + cb = 2 tau c + G(c) - tau^2 d(x),          that is, for tau = 1,   (alpha-beta) (G(alpha,beta) + 2 - alpha - beta) = d(alpha,beta),
where d is a multiplier of norm <= 1 and 1 - hG is a multiplier of norm <= 1 + O(h^2). Then
     ||c - h(ac+cb)|| <= (1 - 2 h tau) N + h tau^2 + O(h^2) = N - h N^2 + O(h^2)   for tau = N.
In a bimodule that is only normed, the multipliers must be averages of maps y -> u y v with unitary u, v. The kernels cos(phi_alpha-phi_beta)
and sin(phi_alpha-phi_beta) are of this kind (average of e^{i phi} y e^{-i phi} and its adjoint form), so is h(alpha)-h(beta) with osc h <= 1.
Necessary: testing beta = 0 gives d(alpha,0) >= 2 alpha - alpha^2, so d(1,0) = 1 and G(1,0) = 0: the pair (tau,0) is the extremal one.
What I found: for spectra in [0,2] the choice G = 0, d = (1-beta)^2 - (1-alpha)^2 works (osc of (1-t)^2 on [0,2] is 1). This proves the theorem
when ||a|| <= 2N, but not in general: for large alpha the divided difference of ((t-1)_+)^2 is not a dissipative kernel.
How far it gets: the reduction to one kernel identity, and the case ||a|| <= 2N. The explicit kernels for all of [0,infinity) I did not find in
the time I gave it.
A counterexample would be a norm (say the trace norm) and a matrix with |||x||| = 1 and Re z(ac+ca) < N^2 for a norming z.
