# Von Neumann Algebras: the LaTeX source

*Von Neumann Algebras. The general theory with proofs*, December 2026. The PDF is in the
[latest release](https://github.com/KokunoYumeto/operator-algebras-reference/releases/latest/download/VON_NEUMANN_ALGEBRAS.pdf).

- `VON_NEUMANN_ALGEBRAS.tex`: the whole book in one file, bibliography included;
- `book.sty`: the layout.

To typeset it, run

```
pdflatex VON_NEUMANN_ALGEBRAS
pdflatex VON_NEUMANN_ALGEBRAS
makeindex VON_NEUMANN_ALGEBRAS
pdflatex VON_NEUMANN_ALGEBRAS
pdflatex VON_NEUMANN_ALGEBRAS
```

The four characters in the margin beside a statement (`\tagof{03O4}`) are its permanent tag. Its page on the web is
`https://kokunoyumeto.github.io/operator-algebras-reference/t/03O4/`.

The text was written by an AI system, Claude Opus 5.6 (Anthropic) at effort max. A second run of the same model has derived all proofs again. No mathematician has
checked it. If you find a mistake, please [open an issue](https://github.com/KokunoYumeto/operator-algebras-reference/issues).

Any rights we hold in this book are dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/): copy it, change it, translate it, print it.
