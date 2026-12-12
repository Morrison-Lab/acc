<!-- README.md is generated from README.Rmd. Please edit that file -->

# acc (Algorithmic Computability and Complexity)

<!-- badges: start -->
<!-- badges: end -->

`acc` collects the computability and complexity
that computer science and data science courses use,
as [Quarto](https://quarto.org/) fragments.
It renders on its own as a website,
and course sites link to its pages by URL.

## Using these notes in another site

Link to the pages by URL.
A host site that keeps a copy of this repository at its root, named `acc`,
can also include fragments with paths that start with `acc/`.

Quarto resolves `@id` cross-references only within one rendered page,
so a host site that links to a result here
uses an explicit link to the page and anchor.

## Building the site

This repository uses the `latex-macros` submodule for its LaTeX macros,
so clone it with submodules:

```sh
git clone --recurse-submodules https://github.com/Morrison-Lab/acc.git
cd acc
quarto preview
```

## Provenance

The site scaffolding comes from the
[qwt](https://github.com/Morrison-Lab/qwt) Quarto website template,
with the fragment-library setup of
[pds](https://github.com/Morrison-Lab/pds).
