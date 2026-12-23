# The LaTeX sources of the finished books

- *Von Neumann Algebras. The general theory with proofs*: `VON_NEUMANN_ALGEBRAS.tex`
  ([PDF](https://github.com/KokunoYumeto/operator-algebras-reference/releases/latest/download/VON_NEUMANN_ALGEBRAS.pdf));
- *Modular Theory and Noncommutative Integration*: `MODULAR_THEORY.tex`
  ([PDF](https://github.com/KokunoYumeto/operator-algebras-reference/releases/latest/download/MODULAR_THEORY.pdf));
- `book.sty`: the layout of both.

Each book is one file, bibliography included. To typeset it, run

```
pdflatex MODULAR_THEORY
pdflatex MODULAR_THEORY
makeindex MODULAR_THEORY
pdflatex MODULAR_THEORY
pdflatex MODULAR_THEORY
```

The four characters in the margin beside a statement (`\tagof{03O4}`) are its permanent tag. Its page on the web is
`https://kokunoyumeto.github.io/operator-algebras-reference/t/03O4/`. In the second book "Theorem VN 1.3.1" is Theorem 1.3.1 of the first one.

The text was written by an AI system, Claude Opus 5.6 (Anthropic) at effort max. A second run of the same model has derived all proofs again. No mathematician has
checked it. If you find a mistake, please [open an issue](https://github.com/KokunoYumeto/operator-algebras-reference/issues).

Any rights we hold in these books are dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/): copy them, change them, translate them, print them.
