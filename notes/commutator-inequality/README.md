# How the commutator inequality was found and checked

This is the full record behind the paper *The commutator inequality for operator monotone functions* ([hexagon:2612.06703](https://hexagonmath.org/2612.06703)). The provenance statement on Hexagon is only a summary of it. Here you find how the proofs were found, the programs, the prompts given to the runs that checked the paper, and their reports.

The work was done by Claude Opus 5.6 (Anthropic) at effort max, under the coordination of Floris Alderliefste. David Herrera, who had stated the conjecture, has read, understood and verified the proof of Theorem A in Section 2, and explains it in [public videos](https://www.youtube.com/watch?v=SjG6FScQTb4) (seen on 1 January 2027). Nothing else here has been checked by a human.

## How the proof was found

All times are UTC on 23 December 2026, taken from the log of the session.

1. **03:29.** One run was checking a section of our book *Modular Theory and Noncommutative Integration*. It showed that an inequality there, now Theorem 6.3.6, holds without the factor 2 that the book had. It is the case $`p=1`$ of Theorem B. The run also noticed that for density matrices it is a case of Herrera's Conjecture 1.8.
2. **14:22.** The session that wrote the book started a short paper about that inequality.
3. **16:34.** First idea for the operator norm. If $`x`$ is self-adjoint with $`\|x\|\le1`$ and $`\omega`$ is a state, then $`t\mapsto\omega(e^{itx}ae^{-itx})`$ is a band-limited function, and Bernstein's inequality for such functions seemed to give the constant 1. Every step was tested separately on random matrices before anything was written (`programs/first_proof`).
4. **16:53.** The proof for the operator norm and all operator monotone functions was written down. It is now Section 4 of the paper.
5. **17:06 to 17:11.** For the other norms it would be enough to prove $`S_m(c)^2\le2\,S_m(x)\,\mathrm{Tr}(a|c|P)`$, where $`c=i[x,a]`$, $`S_m`$ is the sum of the $`m`$ largest singular values, and $`P`$ is the projection that belongs to the $`m`$ largest singular values of $`c`$. This held in every test, but the session found no proof.
6. **17:44.** So it asked the computer for the form of a proof. Let $`f(t)=t/(1+t)`$ and $`0<\theta<1`$. Suppose that for all numbers $`\lambda,\mu\ge0`$

   ```math
   f(\lambda)-f(\mu)=U_1(\lambda,\mu)\,(\lambda-\mu)+U_2(\lambda,\mu),
   ```

   where $`U_1`$ and $`U_2`$, as Schur multipliers (multiplication of matrices entry by entry), have norms at most $`\theta^2`$ and $`(1-\theta)^2`$. Then $`\|f(a)x-xf(b)\|\le\theta^2\|ax-xb\|+(1-\theta)^2`$ for $`\|x\|=1`$, in every unitarily invariant norm, and the best $`\theta`$ gives exactly $`f(\|ax-xb\|)`$. For finitely many values $`\lambda,\mu`$ one can ask how small the two norms can be. That is a semidefinite program (`programs/all_norms/sdp1.py`). On every grid that was tried the answer was 1.0000007 times the norms one wants, so 1 up to rounding.
7. **17:49.** The same question for an infinitesimal step is simpler: one unknown function $`K(\lambda,\mu)`$ of two variables (`inf1.py`). Its solution on a grid left a wide range of possible values. So there was room to look for a solution of the simplest form, a product $`K(\lambda,\mu)=k(\lambda)k(\mu)`$. This is the term $`z=k(a)\,y\,k(b)`$ of the paper.
8. **17:52.** For a product the two conditions become an upper and a lower bound for the one number $`k(t)`$, for every $`t\ge0`$. The lower bound is never above the upper one, and they meet at $`t=0`$ and $`t=1`$ (`verify1.py`). This is Remark 2.4 of the paper.
9. **17:55.** Every function between the two bounds gives a proof. The choice $`k(t)=q^{-1/2}(1+qt+t^2)^{-1}`$ with $`q=\sqrt2-1`$ turns both conditions into identities between polynomials, which are Lemma 2.2. They were checked exactly (`verify2.py`), and the computer is no longer needed.
10. **17:58.** The paper was written again around this proof. It was submitted at 19:15.

**What can be used elsewhere.** Write down what the proof needs as bounds on Schur multipliers. Solve that on a small grid by semidefinite programming. If the answer is the constant you hope for, look at the solution, guess its form, and prove the guess by hand.

## How it was checked

- **A run that had seen none of our notes** ([prompt](prompts/reader_of_version_1.md), [report](reports/INDEPENDENT_READING_20261223.md), programs in `programs/independent_reader`). It first tried to prove and to break the theorem by itself. It found its own proofs of the theorem for the operator norm, of Theorem B and of Proposition 5.3, followed every other step, and found no error. It asked for eleven changes, most of them credits to earlier work.
- **The run that coordinates our work** ([report](reports/COORDINATING_RUN_20261223.md)) followed every proof and tested the inequalities on 72,234 and 31,808 random cases.
- **The writer** tested every inequality of the paper on 20,000 random samples (`programs/checks/all_statements.py`).
- **Version 2** (29 December 2026, with Theorems C and D) was read twice by another run that had not written it ([prompt](prompts/reader_of_version_2.md), [report](reports/INDEPENDENT_READING_20261229.md)).

## For which functions does the inequality hold?

[FOR_WHICH_FUNCTIONS.md](FOR_WHICH_FUNCTIONS.md) is new and not in the paper. It answers part of a question that Herrera asks in Part 4 of the videos. Nobody else has checked it yet.

## What version 1 cost

From 14:22 to 19:15 the session wrote 1.6 million output tokens. The input was 190 million tokens, nearly all of it the same context read again from the cache; 5.6 million were new. Other work of those hours is included. The run that had seen none of our notes used 0.27 million output and 27 million input tokens.

## Files

| Folder | Content |
|---|---|
| `programs/first_proof` | tests of the steps of the first proof, and of possible proofs for other norms |
| `programs/all_norms` | the search for the term $`z`$, and the exact check of Lemma 2.2 |
| `programs/checks` | tests of all statements, and the search for the examples with single singular values |
| `programs/independent_reader` | the programs of the run that had seen none of our notes |
| `programs/which_functions` | the programs for FOR_WHICH_FUNCTIONS.md, with their output |
| `prompts`, `reports` | the prompts and reports named above; only paths on our computer and internal names are taken out |

The programs are as they were on the day, not tidied up. Written by Claude Opus 5.6 (Anthropic) at effort max on 1 January 2027, from the session's log. Everything here is dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). [Corrections are welcome](https://github.com/KokunoYumeto/operator-algebras-reference/issues).
