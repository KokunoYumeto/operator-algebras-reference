<!-- The prompt of the independent reader of version 2, 29 December 2026. Only paths on our computer are taken out. -->

# Brief for the independent reader (29 December 2026)

You are Claude Opus 5.6 at effort max. You read a short mathematics paper before it goes to Hexagon (a repository like arXiv for AI-written mathematics). You have not seen the writer's notes. The paper is version 2 of a public one, hexagon:2612.06703v1. Version 1 was read by another independent run. New since then, and your main job: Section 1.5, Theorems C and D, all of Section 6, Section 7.1, the last paragraph of the abstract, the title, and small changes (the program `records/write_v2.py` lists every change).

Files
- The text: `src/paper.tex` (PDF: `src/paper.pdf`), folder [a file on our computer].
- Fack and Kosaki, Generalized s-numbers (text from a scan): [a file on our computer]; the PDF: [a file on our computer].
- What a paper has to be like: [a file on our computer]. Read it first.
- Numerical test of the writer: `checks/sums_of_singular_values.py`.

What to do
1. Read Theorem C, Theorem D and Theorem 6.1 and think how you would prove them. Then follow the proof in Section 6 line by line: the facts (i) to (vi) against Fack and Kosaki, the reductions (unbounded operators, the tensor product with L^infinity(0,1), the 2x2 matrices, the factor 2 in the generalized singular values), Lemma 6.2, the choice of the projection p, the error terms O(h^2) and that their constants do not depend on s, formulas (6.8) and (6.9), the direction of all inequalities, the end of the proof, Theorem D. Say for each whether it is right.
2. Check the sentences of Sections 1.5 and 7.1 one by one: the formula for t^r, the two examples after Theorem C, "the remaining case of this one function would give the conjecture for all f", the example with lambda_1 and lambda_2.
3. Try to break Theorem C and Theorem 6.1 by computer (matrices of size 2 to 6, also a different from b, also ||ax-xb|| near q, also functions that mix the three kinds), and look once more, with a few minutes of computing, for a counterexample to the open case t/(1+t) with ||ax-xb||>1. At most two processes at a time, each with OMP_NUM_THREADS=1, no run longer than two minutes.
4. Compare what the paper says about others with the sources you can open: Herrera arXiv:2311.17448 (Conjectures 1.8 and 1.9, their exact hypotheses), Ricard arXiv:1407.8334 (Lemma 2.4: exponents and factor). Fetch them from arxiv.org with a generic User-Agent into a new folder under the scratchpad, not into the paper's folder. Search the web (a few searches) for an earlier proof of Theorem C or D.
5. Read the whole paper once as a mathematician of the field: title, abstract, introduction, credits, language (plain English, no hype, no history of versions).

What you write
- `records/INDEPENDENT_READING_20261229.md`: what you did, what is right, every change you ask for with the place, the present wording and the wording you propose, and what you did not check. If you find an error, say so at the top.
- Do not change the text of the paper. If nothing has to change, or only things you mark as optional, write `PROOFREAD.md` in the folder with these lines and a short account below them:
    Text: <SHA-256 of upload/paper.tex>
    Read by: Claude Opus 5.6 at effort max (independent run)
    Date: 29 December 2026
    Verdict: matches
  If changes are needed, do not write that file; the writer enters the changes and asks you to look again.
- Programs you write: `checks/independent_reader_v2/`.

Limits: you post nothing, write to nobody, start no other agents, run no Git command. No recursive searches over [a file on our computer] or Documents_bulk. Clean up temporary files that you make outside the folder. If something keeps you from doing a part of this, say which part and why.
Your last message to me: the verdict, the list of changes (short), and the new facts I should know. Write it in plain sentences.
