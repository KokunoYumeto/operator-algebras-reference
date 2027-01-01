# Independent reading of version 2 (29 December 2026)

Reader: Claude Opus 5.6 at effort max, an independent run. Text read: `src/paper.tex` = `upload/paper.tex`, SHA-256 `0e00de06845fb22a4fd5d5c16023e9b09e2903226a4a738b2b24658eb52d034b`.

**Verdict. The mathematics is right.** I derived every step of Section 6 (Theorem 6.1, Lemma 6.2, Theorems C and D) and found no error. The text needs seven small changes before it goes out: one sentence about earlier work is not true as it stands, two credits are missing, one letter is used for two things, and three sentences say slightly more or less than what is meant. So I have not written `PROOFREAD.md`. All changes are in `checks/independent_reader_v2/proposed_changes.py` as exact replacements; a copy with them compiles without warnings (19 pages).

## 1. Changes that are needed

Numbers are those of the PDF.

1. **Section 1.5, after Theorem C: an earlier proof of a case.** Bhatia and Kittaneh proved (1.4) with the factor 1 for 2x2 matrices with a = b, every contraction x, every unitarily invariant norm and all f [BK97, Remark 4]; Herrera reports it in Example 9.2 (p. 34) and shows that it holds for every nonnegative concave f.
   Now: "For general \(x\) we know no earlier proof of \eqref{e:her0} with the factor \(1\) for all unitarily invariant norms, whatever the nonlinear function~\(f\)."
   Proposed: "For \(2\times2\) matrices with \(a=b\) and general \(x\) Bhatia and Kittaneh proved \eqref{e:her0} with the factor \(1\) for all~\(f\) \cite[Remark~4]{BK97} (quoted after \cite[Example~9.2]{Her23}). Apart from this we know no earlier proof of \eqref{e:her0} with the factor \(1\) for general \(x\) and all unitarily invariant norms, whatever the nonlinear function~\(f\)."

2. **Section 1.5, after Theorem D: two credits.** (a) For x = 1 the inequality is known, for all p >= r and every von Neumann algebra: [Ric15, Lemma 2.1 and Section 3]; for the history see [Ric18, Section 1]. (b) For general x and all p > 0, so also for r < p < 1, Ricard proved it with a constant that depends on p and r: [Ric18, Proposition 5.1 and Remark 5.3].
   Now: "For \(p\ge1\) Ricard \cite[Lemma~2.4]{Ric15} proved it with the additional factor \(2^r\) on the right."
   Proposed: "For \(x=1\) it is known (see \cite[Lemma~2.1 and Section~3]{Ric15} and the references there). For general \(x\) Ricard proved it with the additional factor \(2^r\) on the right if \(p\ge1\) \cite[Lemma~2.4]{Ric15}, and with a factor that depends on \(p\) and \(r\) for all \(p>0\) \cite[Proposition~5.1]{Ric18}."

3. **Same place: our own book.** Theorem D, and Theorem 6.1 for the functions beta t + int log(1+t/r) d omega(r), are public since 27 December in the second edition of the book that the paper cites as [MT26] (Corollary 8.9.8 and Theorem 8.9.7, p. 379; tags 0K66, 0K65), with the same proof. New in the paper are the functions t/(q+t). A reader who finds both should be told.
   Proposed, after the sentence of 2: "Theorem~\ref{thm:D}, and Theorem~\ref{t:sums} for \(\rho=0\), are also in the second edition of our book \cite[Theorem~8.9.7 and Corollary~8.9.8]{MT26}." (rho is the measure of point 4.)

4. **Theorem C, formula (1.5): the letter m has two meanings**, the measure dm(q) and the number m of singular values. Write \(\dd\rho(q)\) in (1.5) and "\(\rho\) on \([N,\infty)\)" in the line below it. (rho is not used elsewhere.)

5. **What Conjecture 1.8 says.** Herrera states it for operators A, B >= 0 on a Hilbert space that are compact with finite norm, and not only for matrices.
   Section 1.5, now: "So Theorem~\ref{thm:C} proves Conjecture~1.8 of \cite{Her23} for these functions, for example". Proposed: "... for these functions and for matrices, for example".
   Section 7.1, now: "Conjecture~1.8 in \cite{Her23} says that \eqref{e:her0} holds for matrices with \(\|x\|\le1\), all operator monotone functions \(f\ge0\) and all unitarily invariant norms. For the operator norm it is a case of Theorem~\ref{thm:A}, and for the functions of Theorem~\ref{thm:C} it is true."
   Proposed: "Conjecture~1.8 in \cite{Her23} says that \eqref{e:her0} holds for \(\|x\|\le1\), all operator monotone functions \(f\ge0\) and all unitarily invariant norms, for matrices and also for compact operators \(a,b\ge0\) with finite norm on a Hilbert space~\(H\). For the operator norm it is a case of Theorem~\ref{thm:A}. For the functions of Theorem~\ref{thm:C} it is true for matrices, and by Theorem~\ref{t:sums} with \(\mathcal N=B(H)\) the inequality for the sums of the \(m\) largest singular values holds for compact operators too." (I would not claim all norms on ideals of B(H): Ky Fan's dominance theorem needs a condition on the norm there.)

6. **Abstract.** Now: "for other functions it remains open". Theorem C covers more than the three functions that are named, so this is not literally true. Proposed: "in general it remains open".

7. **Section 7.1, "For matrices the lemma says that the positive eigenvalues ... of i[x,a_s] satisfy ..."** Lemma 6.2 needs the symmetry u of Section 6.2. Without it the statement is false: there is a 3x3 example with 2<eta_1, a eta_1> = 0.9924 lambda_1 (`lemma_without_symmetry.py`, 50 digits). Proposed: "For matrices, and after the reductions of Section~\ref{sec:reductions}, the lemma says ..." with \label{sec:reductions} at \subsection{Reductions}.

## 2. Optional

The first three are in the program too (argument `optional`).

- **O1. Theorem D holds for p = r in every von Neumann algebra,** not only with a trace. So the theorem and the abstract can say r <= p < infinity, and the last paragraph of Section 6 can go. Proof: for q > r the operators h^{r/q}, k^{r/q} lie in L^q(M), and Theorem D for q says mu_1(h^{r^2/q}x - xk^{r^2/q}) <= mu_1(h^{r/q}x - xk^{r/q})^r if ||x|| = 1, because mu_1 is the norm of L^q(M) and of L^{q/r}(M) [FK86, Lemma 4.8]. For q -> r both operators converge in the measure topology (t^{r/q} -> t uniformly on bounded sets), and mu_1 converges by [FK86, Lemma 3.4 (ii)], since t -> mu_t of the limits is continuous (a multiple of t^{-1/r} and of t^{-1}). I recommend this one.
- **O2. Theorem 6.1 does not need that y is tau-compact.** Bounded a, b, y != 0; (e_i) a quasi-central approximate unit of the ideal of tau-compact elements [Arv77, Theorem 1; the paper is already cited, but I give the number of the theorem from memory, so check it before it is printed]; 0 < theta < 1, x_i = theta e_i x e_i. Then ax_i - x_ib and f(a)x_i - x_if(b) are theta e_i y e_i and theta e_i(f(a)x - xf(b))e_i up to operators whose norms tend to 0, the first is tau-compact with norm at most N for large i, and T-integrals of mu_t are lower semicontinuous under strong convergence of bounded nets. Text in the program, as a remark after the proof of Theorem 6.1.
- **O3. Example 7.1 with f(t) = t/(t+14) in place of t/(t+8).** The norm of [a,x] is 13.47, so t/(t+8) is not a function of Theorem C, and the example does not show that Theorem C itself needs sums. With 14 it does: characteristic polynomial of i[x,f(a)]: lambda^3 - (2243/17424) lambda + 7/1089, s_3 = 0.05096... > f(0.7466...) = 0.05062.... The same happens for log(1+t/8): 0.08928... > 0.08922....
- O4. If in (1.5) both measures live on (0,infinity) and rho((0,N)) = 0, the remark "(If N = 0, ...)" is not needed.
- O5. Abstract: "positive h, k in the L^p-space of an arbitrary von Neumann algebra" does not say where x is; "and x in the algebra" would do.
- O6. Proof of Lemma 6.2: Lemma 4.1 supposes N > 0; for kappa = 0 there is nothing to prove. Half a sentence.
- O7. The program in `upload/anc` names the paper by a title that is not that of version 2.
- O8. A short description of the class: for rho = 0 the functions (1.5) are exactly beta t + int_0^infinity t/(1+st) h(s) ds with a nonincreasing h >= 0. So (t-1)/log t (logarithmic mean), t log t/(t-1) and log(1+t^r) belong to it.

## 3. Section 6, step by step

How I would prove it: singular values of a_sx - xb_s along the flow a_s = a(1+sa)^{-1}, a trace version of "a is large where the commutator is large", and a function of s that joins the two sides. That is the proof of the paper.

| Step | Result |
|---|---|
| (i) | Right. FK Lemma 2.5 (ii), (iii), (vi); the estimate of mu_t(y) - mu_t(z) from (v) with s -> 0 and right continuity. |
| (ii) | Right. Lemma 2.5 (iv), Corollary 2.8. |
| (iii) | Right. Theorem 4.4 (ii). |
| (iv) | Right. Theorem 4.2 (iii) with f(t) = t, T -> infinity, Proposition 2.7 and abs(tau(w)) <= tau(abs w). |
| (v) | Right. Lemma 3.4 (i). |
| (vi) | Right: 0 <= z_+ = eze <= eye. |
| Two functions are enough | Right. a/r, b/r; the two bounds with max(1,t) hold (Bernoulli for the first); norm integrals, Fubini. |
| Unbounded a, b | Right. (6.2) is algebra in the measurable operators; norms and mu_t go down, so q >= N stays true; convergence in measure; Fatou and monotonicity of f. |
| Tensor product with L^infinity(0,1) | Right. No minimal projections because of the diffuse centre, also after passing to 2x2 matrices. |
| 2x2 matrices, factor 2 | Right. abs(z) = z_+ + z_- with equal distributions gives mu_t(z_+) = mu_{2t}(z), and abs(i[x~,a~]) = diag(abs y*, abs y) gives mu_{2t} = mu_t(y). (6.4) and the Lipschitz estimate follow. |
| Lemma 6.2 | Right. mu_t(pd_+) = mu_t(d_+) for t < tau(p), 0 after it (checked for nu > 0 and nu = 0); d_- = u d_+ u; both traces lie in [0, kappa]; kappa = tau(wd); type 2 because norm x <= 1; Lemma 4.1. |
| Choice of p | Right. nu = mu_T(d_+) > 0 if the support has trace > T; right continuity and tau-compactness give the two inequalities; p commutes with d. (6.5) holds in both cases. |
| (6.6) | Right. a_{s-h} - a_s - h a_s^2 = h^2 a_{s-h} a_s^2, norm <= h^2 K^3 with K = norm a, so the constant does not depend on s. |
| (6.7) | Right, both inequalities; trace p < T is harmless, because the extra part of the integral is >= 0. |
| (6.8), (6.9) | Right, with signs. With X = p+(v+h)B_h we have X - S = h(B + v p(dc+cd)p) + O(h^2). For the logarithm the second order term is at most 2T norm(X-S)^2, because S, X >= p/2, and for the other function it is estimated in the same way. Uniform in s, v in [0,1]; the bound on h depends only on norm a. |
| Logarithm | Right. w = p k(d_+), k = v l/(1+v l); coefficient >= tau(S^{-1}(B+vB^2)) = tau(B). |
| t/(1+t) | Right. k = l/(1+vl)^2 has derivative (1-vl)/(1+vl)^3 >= 0 on [0,1]; coefficient >= 0. |
| End | Right. v+h = 1-(s-h), n steps with errors O(1/n^2), L(0) and L(1), K(0) and K(1) are the two sides; a_1 = f(a). |
| Theorem D | Right. Homogeneity in x; Lemma 4.8 for all 0 < p < infinity; both integrals are the same number, finite for r < p. N = infinity here, and t^r has no part with t/(q+t). |
| Last paragraph (p = r with a trace) | Right; see O1 for all algebras. |

## 4. Sections 1.5 and 7.1, sentence by sentence

- Ky Fan reformulation: right. The functions (1.5) are operator monotone: right.
- Formula for t^r: right (substitution, one integration by parts, int u^{r-1}/(1+u) du = pi/sin(pi r); 12 numerical checks).
- The two examples: right. p >= r makes the norm with exponent p/r a norm; the trace of log(1+abs y) is log det.
- "The remaining case of this one function would give the conjecture for all f": right. Scaling gives lambda t/(lambda+t), Loewner's formula and the triangle inequality for Ky Fan norms give f - f(0), and f(0) >= 0 only helps the right side.
- p = infinity, r = 1/2: right. Dodds and Dodds for x = 1: confirmed by the introductions of [Ric18] and of Huang, Sukochev, Zanin (2110.09708).
- Section 7.1: lambda_1' = -(lambda_1+1)lambda_1, value 1 at log 2, lambda' = -lambda^2 after it, 2/(2 - log 2) = 1.53039...; bound 1 + 1/2. Right, and gamma_j = 2<eta_j, a_s eta_j>, so the lemma is equivalent to the inequalities stated (with the symmetry, point 7).
- Example 7.1: all numbers right (exact).
- The numerical paragraph agrees with the log file; I ran the program with another seed.

## 5. Computer tests

In `checks/independent_reader_v2/`, one thread each, at most two at a time, none over two minutes, outputs beside the programs.

- `steps_of_section_6.py`: about 4,200 random cases, 2n x 2n, a != b. Lemma 6.2 holds; the coefficients in (6.8), (6.9) agree with difference quotients to 1e-8; the defects in (6.10), (6.11) stay of order h^2; L and K decrease.
- `theorem_c_mixed.py`: gradient search on mixtures of all three kinds, one q equal to N, n = 2..6, all m, a != b and a = b, about 8,100 starts. Largest quotient 1.000000000000 (rounding), never above.
- `theorem_6_1_weighted.py`: direct sums of matrix algebras with different weights and all T, about 4,000 starts. No quotient above 1.
- **Open case t/(1+t), commutator norm > 1: no counterexample.** Four searches: random starts for q/N from 0.7 to 0.001 (`open_case_random.py`, largest quotient 0.99999); the limit in which the k largest singular values are infinite, where the weights are worst (`open_case_limit.py`); x of rank one, where the statement is an inequality for two random variables (`open_case_rank_one.py`); and a search that starts where the functional K increases and follows it to s = 1 (`open_case_homotopy.py`, `open_case_homotopy2.py`). A first run of the last one printed quotients of 1.6; they were rounding errors of matrices with very large entries. With the eigenvalues of a and b bounded by 1.6e5 they disappeared, and I computed the best case again with 60 digits.

## 6. What others did

- Herrera, 2311.17448 (TeX and PDF): Conjectures 1.8 and 1.9 on pp. 5 and 6, hypotheses as in point 5; 1.10, 5.1, Theorems 1.11, 1.12, 9.8 and the page references of Section 1.2 are right.
- Ricard, 1407.8334, Lemma 2.4: p >= 1, 0 < theta <= 1, x in L_p^+, b in M, factor 2^theta, exponents as in the paper; for semifinite algebras there, for all in his Section 3; two operators by the 2x2 trick. Right.
- Loring and Vides (v3): Conjecture 1.6, Lemma 1.7, p. 5. Right.
- Search for an earlier proof of Theorem C or D: six web searches, arXiv, the works since 2015 that cite [BK97], [Ric15], [Ric18] (OpenAlex; it knows none that cites Herrera), and all 12,746 works on Hexagon. Found: nothing with the factor 1 except point 1 and our book. With unspecified constants, in semifinite algebras and for more functions: Huang, Sukochev, Zanin, 2110.09708, Corollary 7.2; it may be cited but need not be.
- DOIs, volumes and pages of the new references agree with Crossref.

## 7. The rest of the paper

Read once as a whole, with the calculations: Lemma 2.1, the two identities of Lemma 2.2 (exact), Proposition 2.3 with its scaling and error term, both steps of Theorem A, Section 3, Lemma 4.1 with the residues, Lemma 4.2, the second proof, Corollary 4.3, Theorem B, Proposition 5.3, Proposition 7.2. All right. The language is plain, the outline of the proof is in the introduction, there is no history of versions. "The proofs are elementary" is a little strong for Section 6, which uses generalized singular values; I leave it to the writer.

## 8. New facts, not needed for the paper

1. **K really can increase.** For t/(1+t) and commutator norm > 1 the functional K(s) of Section 6.5 is not monotone, already for 2x2 matrices and m = 2: a = diag(10^8, 0), x = p e_1^*, p = (0.95, (1-0.95^2)^{1/2}), b with entries b_22 = 1/2, b_12 = 2/p_2, b_11 = 2 b_12^2; singular values 9.5e7 and 2; K(0.001) - K(0) = +1.1e-4 (60 digits). K(1) is much smaller. So a proof of the open case needs another functional and not a better lemma for this one.
2. **More functions without a condition on N.** With the bound norm d_s <= 1/s from Theorem A in place of norm d_s <= norm d_0, the proof of Section 6 also gives f(t) = log(1+t/r) + kappa t/(r+t), 0 <= kappa <= 1, for all a, b: the weight v l/(1+vl) + kappa l/(1+vl)^2 is nondecreasing on [0,1/s], because 2 v kappa <= v + kappa. For kappa = 1, r = 1 this is the derivative of t log(1+t). It is outside of (1.5) if N > r. Tested in `theorem_6_1_weighted.py`.
3. **A question that contains both conjectures.** For the Ky Fan norms the numbers support the sharper inequality s_1(z)+...+s_m(z) <= max of t_1 f(s_1(y)/t_1)+...+t_m f(s_m(y)/t_m) over t_j >= 0 with t_1+...+t_k <= s_1(x)+...+s_k(x) for all k; y = ax-xb, z = f(a)x-xf(b), x arbitrary. It gives (1.4) if norm x <= 1 and (1.1) for Ky Fan norms by concavity; for powers it would give norm(a^r x - x b^r)_s <= norm(x)_q^{1-r} norm(ax-xb)_p^r with 1/s = (1-r)/q + r/p, that is Theorem A (q = p) and Theorem D (q = infinity) in one. About 19,000 starts, four functions, n <= 4: no quotient above 1 (`common_sharper_form.py`). Not proved.

These facts are not entered in `knowledge/04_research/state/OPERATOR_ALGEBRAS.md`; that is left to the writer.

## 9. Not read, not checked

- Not opened, because I had no access or did not need them: [BK97], [And88], [DD95], [BKS75], [Joc99], [JLM20], [Ped90], [Ped93], [OP89], [Boy90], [Arv77], [Kit86], [Kit02], [KK87], [Haa79], [Ter81]. What the paper says about the first ones agrees with Herrera, Ricard and Huang, Sukochev, Zanin. Kittaneh's two newly cited papers were blocked at their sites (AMS, Project Euclid); of [Kit86] I saw only a summary of the abstract in a search result, and it fits the sentence in Section 1.4; the inequality of [Kit02] is the case x = u, a = b = p of Proposition 5.3.
- Fack and Kosaki: Section 2, Lemma 3.4, Theorems 4.2 and 4.4, Lemma 4.8, in the text of the scan, pp. 276, 281, 286, 294 also as pictures. The rest not.
- Herrera: pp. 1 to 8, parts of Sections 4 and 5, Section 9 up to Theorem 9.8. Ricard 2015: all. Ricard 2018: introduction, statements, Section 5. Huang, Sukochev, Zanin: introduction and Section 7.1. Loring and Vides: pp. 4 to 6.
- The state file on operator algebras: the entries on this subject, not the whole. The records of version 1: only `write_v2.py`.
- No notice of Claude Code stopped anything.

# Second reading (29 December 2026, afternoon)

Text read: SHA-256 `6e31aa2637c84dde3632076a1fce193664e716c69cf952a4bf4286c1bb346008` (20 pages). I rebuilt the text of the first reading and compared it with this one by program, so I saw every change. I read all changed places line by line and looked at all 20 pages of the PDF.

**Verdict.** All changes of the first reading are entered as I meant them, and the new mathematics is right. Four sentences in Section 7.1 still have to change. So I have not written `PROOFREAD.md`. The replacements are in `checks/independent_reader_v2/proposed_changes_second.py`; the text with exactly these four has SHA-256 `d681c62a957e1a85af9516ec501e6991b9e49d5c1b80d4dd308a932cb8423428`, compiles without warnings (20 pages), and for that text the verdict is "matches".

## What still has to change

1. "It is open for other functions" is not true any more: Remark 6.3 proves it for functions that are not in Theorem C (N > r). New: "For the functions of Theorem C and of Remark 6.3 it is true for matrices, and by Section 6 with N = B(H) ... holds for compact operators too. In general it is open, for example for ...".
2. "There may be an inequality that contains Theorems A and D for powers": the question is about matrices and Schatten norms only. New: "For powers and the Schatten norms of matrices Theorems A and D may have a common form."
3. "for q = infinity it is Theorem D. We have not found a counterexample by numerical search.": it is a case of Theorem D (matrices, p >= 1), and there was no program for this search, although the paper names the program of the other one. I wrote one and ran it: `checks/independent_reader_v2/question_powers.py` and `question_powers_output.log`, both to be put among the ancillary files. New text names it, and says that the case b = 0 is known (three lines theorem for a^z x), which explains the exponents.
4. "Both conjectures are about sums of singular values" now stands behind the question and is unclear. New: "Conjectures 1.8 and 1.9 of [Her23] are both about sums of singular values."

Optional: Remark 6.3, "For let r = 1." -> "To see this, let r = 1."

## What is new in the text

- **Theorem D for p = r:** right. h^{r/q} is in L^q(M), its r-th power is h^{r^2/q}; mu_1 is the norm on both spaces (Lemma 4.8); convergence in measure, because the spectral projections of h and k for large values have small trace; the limits have continuous mu_t, so Lemma 3.4 (ii) applies.
- **Remark 6.3:** right. norm d_s <= 1/s (subtract 1/(2s) from a_s); k' as printed; the numerator is v + kappa - (kappa-v) v lambda, and at lambda = 1/s, s = 1-v, it is nonnegative because v + kappa - 2 kappa v >= 0 on [0,1]^2; by Lemma 6.2 the coefficient of h is at least tau(S^{-1}B) + v tau(S^{-1}B^2) + kappa tau(S^{-2}B^2) - kappa tau(S^{-2}B^2) = tau(B); L(1) + kappa K(1) dominates the left side because (6.4) is a norm. Tested: 1,500 random cases with norms of the commutator up to about 300, L + kappa K never increases, no quotient above 1.
- **The description of the class with rho = 0:** right (h(s) = omega((0,1/s))), and so are the two examples: h(s) = (1+1/s)/(log(s)^2+pi^2) for (t-1)/log t and h(s) = arg(1+s^{-r}e^{i pi r})/pi for log(1+t^r), both nonincreasing; the integrals agree with the functions numerically.
- **Example 7.1 with t/(t+14):** right (exact).
- **The question:** no counterexample from 23,040 starting points, n = 2..5, both q >= p and q < p, end points included; largest logarithm of the quotient -3.8e-7.

## The sentences on the work of others

- [Kit02], Section 5: exactly the statement of the abstract (seen at Crossref).
- [Kit86], Section 1.4: the abstract (seen as a review in the MaRDI portal) gives, for A+B >= abs X, abs X^*, the lower bound norm(AX+XB)_p^p + norm(AX^*+X^*B)_p^p >= 2 norm(X)_{2p}^{2p}. So "lower bounds of norm(ay+yb)_p" is right; that the argument is close to the last step of Theorem B I could not check, because the paper itself was blocked.
- Ricard, Herrera, Bhatia and Kittaneh: as in the first reading. The paper does not mention Huang, Sukochev and Zanin; it need not.
- The words for the metadata say "For the other operator monotone functions the conjecture remains open": better "In general the conjecture remains open", for the reason of point 1.

# Third look (29 December 2026)

Text: SHA-256 `d830c9e727a01c77ed88e5d84b103cd10676bcd2a754e850c6e065a8a3b3eb0a`, src and upload the same. The four replacements and the optional one are in, and nothing else has changed since `6e31aa26...` (with "To see this, let r = 1" undone the text has the SHA-256 `d681c62a...` of the second reading). Pages 15 to 17 of the PDF looked at; `question_powers.py` and `question_powers_output.log` in `upload/anc` are identical to mine. `PROOFREAD.md` is written, verdict "matches".

Two things about the records, not about the paper:
- `records/metadata_words.json` (09:22) still has "For the other operator monotone functions the conjecture remains open."
- `records/write_v2.py` with `changes_after_reading.py` does not give the present text any more (the later changes were made by hand). Whoever runs it overwrites `src/paper.tex` and `upload/paper.tex` with an older text.
