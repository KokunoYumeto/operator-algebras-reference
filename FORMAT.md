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

## Draft and finished book

- The old text is a draft: the mathematics is there, but a result can stand in several places. It is rewritten subject by subject into **books** of a few hundred
  pages, which can be read from beginning to end. A book holds every result once, with a full proof. Where a classical proof teaches something else than a short one,
  both are given, with a sentence that says what each of them shows.
- The sections of a finished book stand first in the chapters of the reference, and the website marks them. They take the place of the old entries on their
  subject. The old text of an entry stays readable at its old address.
- A book is called finished after a second reading in which all its proofs were derived again.

## On GitHub

The site, every finished book as a PDF with its LaTeX source, the whole reference as one PDF and one PDF for each volume with the LaTeX source, and the data.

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
