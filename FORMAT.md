# The format of our references

For the references on operator algebras (OA) and on linear PDE and microlocal analysis (MA), and for every later one (algebraic geometry,
the Langlands programme, the other courses). In force since 22 December 2026; it replaces the chapter standard of 19 December 2026.

## One entry

1. **Head:** the kind (theorem, lemma, definition, example, exercise, …), a number, a title in plain words, the tag. The title says what the
   result is, as a mathematician would say it, with formulas set as mathematics.
2. **Setting:** the assumptions the entry shares with others, as a numbered Setting of its chapter, printed once, one assumption a line. The
   entry names it: [Setting 12]. A Setting that adds to the one before it says "Everything in Setting 11" and lists what is added.
3. **Statement and proof**, complete, in LaTeX.
4. **References:** where the literature states or proves it, with the place. Our own lessons and other AI-written texts are never a reference.
5. **Links:** "Theorem 12.7" always leads to the result and prints its present kind and number. An equation of another entry is linked by its
   own label.

The website has an index of the main results by name and a bibliography that lists, for every work, its theorems by their place in it with the entry
where each stands. On the web an entry also shows what it uses, what uses it, and one closed line with the origin of its text and its checks. Nothing else about
how the text was produced stands beside the mathematics.

## A chapter, a volume, a reference

- A chapter opens with two or three sentences on what it contains and with its main results by their usual names. Sections have headings in plain
  words. The bibliography closes the chapter, with one label for a work in the whole reference.
- A finished section (`book/`) has running text between its statements and closes with notes on the origin of the results.
- Chapters are grouped in parts. **One part is one volume**, with its own front page, contents and links, so that it can be read alone. Chapter
  numbers run through all volumes, so that a number means the same everywhere. A reference to another volume prints the number and leads to
  the entry's page on the web.
- The front page of every volume says what the reference is, how to find and cite an entry, how the text was made, how far it was checked, and
  the licence.
- **The tag is the identity of an entry.** It never changes and is never given to another entry. Numbers may change between editions.

## On GitHub and on Hexagon

- GitHub: the site, the whole book as one PDF, one PDF for each volume, the LaTeX source, the data.
- Hexagon: **one post for each volume**, and one short guide for each subject with an index of its volumes. That is about twenty posts for OA and
  MA together, in place of 148 chapters or two files too large to build. A part of more than about 2,600 pages is split where its chapters
  divide it naturally (OA part I: functional analysis; spectral theory; measure and integration; groups and harmonic analysis. OA part X:
  foliations apart). Title: subject, part, "a free reference with proofs". The abstract says that the text is AI-written, that it collects
  known mathematics, and how far it was checked. Before a first post the moderators' rules are read again.

## Language

- Plain words. No words about the process (reviewed, reworked, pinned, retained, source-bound, provider, component, scope), no words that only
  insist (actual, genuine, exact, full, original) where they carry no mathematical meaning.
- Mathematics is set as mathematics everywhere, titles and assumptions included. No typed substitutes (x*, <=, C-star, L2, int, sum), no Unicode
  symbols in place of LaTeX.

## Adding a subject

A new subject needs one file of entries with the fields label, kind, chapter, section, setting (a list of sentences), title, statement, proof,
references, and the outline of parts and chapters. The stations in this folder do the rest: repair of formulas and wording, links, Settings,
chapters, volumes, web pages. What a script cannot decide goes to small batches for an agent, and every answer passes an automatic check that
the mathematics is sign for sign the same. A reading of the mathematics itself is a separate, later step.
