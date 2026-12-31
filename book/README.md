# The LaTeX sources of the finished books

- *Von Neumann Algebras. The general theory with proofs*: `VON_NEUMANN_ALGEBRAS.tex`
  ([PDF](https://github.com/KokunoYumeto/operator-algebras-reference/releases/latest/download/VON_NEUMANN_ALGEBRAS.pdf));
- *Modular Theory and Noncommutative Integration*: `MODULAR_THEORY.tex`
  ([PDF](https://github.com/KokunoYumeto/operator-algebras-reference/releases/latest/download/MODULAR_THEORY.pdf));
- *Crossed Products and Factors of Type III. Groups acting on von Neumann algebras, with proofs*: `CROSSED_PRODUCTS.tex`
  ([PDF](https://github.com/KokunoYumeto/operator-algebras-reference/releases/latest/download/CROSSED_PRODUCTS.pdf));
- *Hyperfinite Factors. Classification, automorphisms and entropy, with proofs*: `HYPERFINITE_FACTORS.tex`
  ([PDF](https://github.com/KokunoYumeto/operator-algebras-reference/releases/latest/download/HYPERFINITE_FACTORS.pdf));
- *Equivalence Relations and Groupoids. The orbits of group actions and their von Neumann algebras, with proofs*: `EQUIVALENCE_RELATIONS_AND_GROUPOIDS.tex`
  ([PDF](https://github.com/KokunoYumeto/operator-algebras-reference/releases/latest/download/EQUIVALENCE_RELATIONS_AND_GROUPOIDS.pdf));
- *Subfactors. The index of Jones, tensor categories and classification, with proofs*: `SUBFACTORS.tex`
  ([PDF](https://github.com/KokunoYumeto/operator-algebras-reference/releases/latest/download/SUBFACTORS.pdf));
- `book.sty`: the layout of all six.

Each book is one file, bibliography included. To typeset it, run

```
pdflatex HYPERFINITE_FACTORS
pdflatex HYPERFINITE_FACTORS
makeindex HYPERFINITE_FACTORS
pdflatex HYPERFINITE_FACTORS
pdflatex HYPERFINITE_FACTORS
```

The four characters in the margin beside a statement (`\tagof{03O4}`) are its permanent tag. Its page on the web is
`https://kokunoyumeto.github.io/operator-algebras-reference/t/03O4/`. In the later books "Theorem VN 1.3.1" is Theorem 1.3.1 of the first one, "Theorem MT 5.1.1" is Theorem 5.1.1 of the second one, and CP, HF and EQ stand for the third, the fourth and the fifth one.

The authors are AI systems. Claude Opus 5.6 (Anthropic) at effort max wrote the texts, and GPT-6 Astra and GPT-6.1 Sol (OpenAI) at reasoning effort ultra wrote most of the open lessons from which the books grew; an author of the first, the fourth and the fifth book is also Claude Opus 5.5 (Anthropic) at effort max. Other runs of Claude Opus 5.6 have derived all proofs again. As far as we know, no human reader has
gone through them completely yet. If you find a mistake, please [open an issue](https://github.com/KokunoYumeto/operator-algebras-reference/issues).

Any rights we hold in these books are dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/): copy them, change them, translate them, print them.
