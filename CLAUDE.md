# Claude Code Instructions

Project guidance for Claude Code (CLI, IDE, and the GitHub Action). The same conventions apply to GitHub Copilot --- see [`.github/copilot-instructions.md`](.github/copilot-instructions.md), which is the source of truth for style.

## Project context

`acc` (*Algorithmic Computability and Complexity*) holds the computability and complexity that Morrison-Lab computer science and data science courses use, as [Quarto](https://quarto.org/) fragments.
The repository was renamed from `ccds` (*Computational Complexity for Data Science*) to `acc` on 2026-12-12, at Ezra's choice.
GitHub Pages does not redirect the old `ccds` address, so links to it were repointed in the course sites.
It renders on its own as a website, and course sites such as `dsa`, `afl` and `csci201` link to its pages by URL,
so a page's path and its `#id` anchors are an interface: renaming either breaks those links.
The scaffolding came from the `qwt` template, with the fragment-library setup of [`pds`](https://github.com/Morrison-Lab/pds).

Authoritative style guides:

- [UCD-SERG Lab Manual](https://ucd-serg.github.io/lab-manual/) (source: <https://github.com/UCD-SERG/lab-manual>)
- [*Principles of Scientific Writing*](https://morrison-lab.github.io/psw/) (source: <https://github.com/Morrison-Lab/psw>), for prose

## Repository layout

- `index.qmd`, `appendix-*.qmd`, and the top-level topic pages --- Quarto
  source pages. The topic pages are listed in reading order in
  `_quarto-website.yml`, in a docked sidebar and in matching navbar
  dropdowns. The navbar's `left` menus mirror the sidebar's `contents`
  one-for-one, so a page added, renamed, or moved must be edited in both.
- `_subfiles/` --- the fragments the topic pages include (created with the first fragment)
- `references.qmd` --- standalone reference page; excluded from the default website
  render (`!references.qmd` in `_quarto-website.yml`), so it isn't part of the
  normal site build
- `_quarto.yml`, `_quarto-website.yml` --- Quarto project + website config
- `acc` --- a self-referential symlink (`acc -> .`), so include paths written
  as `acc/...` (the paths a host site that keeps a copy of this repo at its root would use)
  also resolve when this repo renders standalone. This creates an unbounded
  `acc/acc/acc/...` path loop; `_quarto-website.yml`'s `!acc/` render
  exclusion keeps Quarto's own render-list glob from walking into it, but the
  symlink is not otherwise sandboxed --- avoid recursive/symlink-following
  operations (`find -L`, `rsync -a --copy-links`, unscoped `grep -r`) rooted
  at the repo root; scope such commands to real subdirectories instead.
  **lintr cannot be pointed away from it via `.lintr.R`'s `exclusions` field**:
  `lintr::normalize_exclusions()` always resolves exclusion paths with
  `normalize_path()`, which follows symlinks, so any exclusion naming `acc`
  (the directory, or a file under it) collapses onto the exact same absolute
  path as the real file it aliases and silently excludes that real file too
  --- there is no exclusions-list syntax that can single out the symlinked
  duplicate without also matching the original. `lint-project.yaml` and
  `lint-changed-files.yaml` instead `rm -f acc` right after checkout, before
  invoking lintr, so its directory walk never sees the symlink at all.
- `_extensions/` --- vendored Quarto extensions
- `_extensions/Morrison-Lab/qwx/` --- the lab's shared filters, from [`Morrison-Lab/qwx`](https://github.com/Morrison-Lab/qwx) (do not edit them here;
  fix them in qwx, and the weekly file sync (`.github/workflows/sync-site-scaffolding.yml`) brings the change here:
  each gha list it names also updates the lab extensions that this site has).
  Two of its filters run here, listed by path.
  `cross-page-refs.lua` gives each link to another page its published address, in PDF and Word handouts.
  `watch-callouts.lua` folds and anchors each Read (`.reading`) callout, so it is listed before custom-callout;
  it was a copy of lds's filter in `filters/` until [qwx#12](https://github.com/Morrison-Lab/qwx/issues/12)
- Files shared with the lab's other sites, which `.github/workflows/sync-site-scaffolding.yml` refreshes weekly.
  Edit the originals, never the copies here:
  - in [`Morrison-Lab/qwx`](https://github.com/Morrison-Lab/qwx): `cross-site-xrefs.lua`
  - in [`Morrison-Lab/qwt`](https://github.com/Morrison-Lab/qwt): `fit-slide-math.html`, and the files on gha's [`notes-site` list](https://github.com/Morrison-Lab/gha/blob/main/vendor-shared-files/bundles/notes-site.csv), such as `anchor-index.py` and `theme-picker.html`
- `cross-site-xrefs.lua`, `anchor-index.py` --- links between the lab's sites.
  The filter turns `@mcs:def-big-o` or `[big-O](@mcs:def-big-o)` into a link to the page of mcs that holds the id now, read from mcs's published `anchor-index.json`,
  so a link to another lab site survives the id moving to another page.
  Write a link to another lab site that way, not as a `page.html#id` URL.
  The `post-render` step `anchor-index.py` writes this site's own `_site/anchor-index.json`, so other sites can link here as `@acc:id`
- `data/resources.yml`, `tools/reading_list.py` --- the books and course pages the notes draw on (acc#37);
  the script writes the home page's "Starting materials" list (`_subfiles/_starting-materials.qmd`)
  and each topic page's Read box (`_subfiles/_read-<page>.qmd`) from the YAML,
  so edit the YAML and rerun it (`check-generated-files.yml` fails on stale output)
- `latex-macros/` --- git submodule for shortcode/macro definitions (see `.gitmodules`)
- `fit-slide-math.html` --- revealjs include (`include-after-body`), vendored from qwt by `.github/workflows/sync-site-scaffolding.yml` (do not edit it here),
  that shrinks a displayed formula wider than its slide,
  because [a slide cuts off whatever runs past its right edge](https://github.com/Morrison-Lab/qwt/issues/273)
- `R/`, `man/`, `DESCRIPTION`, `NAMESPACE` --- the project is also a small R package
- `references.bib` --- BibTeX bibliography
- `offwhite.scss`, `theme-picker.html` --- the website's Light / Off-white / Parchment / Dark theme dropdown (the choice is shared with the slides and the other sites on this origin)
- `page-navigation.html` --- HTML include (`format.html.include-after-body`), the same file as in `Morrison-Lab/dsc`,
  that highlights the navbar link or menu holding the open page and adds floating previous/next arrows in the page margins.
  [Without it Quarto highlights the first navbar link that is not a menu, on every page](https://github.com/Morrison-Lab/acc/issues/86)
- `styles.css` --- website styling; `styles-reveal.scss`, `qwt-reveal-toggle.html` (the same dropdown for slides), and the `revealjs-*.lua` filters drive the reveal.js slide output
- `assets/`, `images/` --- static image and asset files (site pages, docs, CI/PR screenshots)
- `.github/workflows/` --- CI workflow definitions
- `.github/scripts/` --- helper scripts used by workflows
- `.github/instructions/` --- path-scoped Copilot rules that attach by file glob (see `.github/copilot-instructions.md`)
- `CONTRIBUTING.md` --- contributor guide
- `_site/`, `_freeze/`, `.quarto/` --- build artifacts (do not edit by hand)

## Style conventions

Mirrors [`.github/copilot-instructions.md`](.github/copilot-instructions.md). Key points:

- **Lists of 3+ items**: use bullet lists rather than comma-separated prose. Always leave a blank line before a markdown bullet list (especially in `.qmd` files).
- **Code chunks**: HTML output folds code by default: `_quarto-website.yml` sets `code-fold: true` (with `code-tools: true`, so readers can show all code at once), as rme does. Keep the default when the *output* (plot, table) is the point and the code is incidental. Set `#| code-fold: false` on tutorial code, short examples, code that is the main focus, and chunks where the console output is the main content.
- **R style**: respect `.lintr.R`. Run `lintr::lint_dir()` before declaring R changes done.
- **Quarto chunks**: prefer chunk options as YAML-style `#|` directives, not as inline `r, opt = val` arguments.

## Working in this repo

- **Don't edit generated files**: `README.md` is built from `README.Rmd`; `_site/` and `_freeze/` are build outputs.
- **Local preview**: `quarto preview` (live reload). Full build: `quarto render`. When verifying a single edited page, render just that page (`quarto render <file>.qmd --to html`) rather than the whole site --- the `/render` command is for the full build.
- **Submodules**: `latex-macros/` is the only git submodule (see `.gitmodules`). Run `git submodule update --init --recursive` after cloning.
- **Spell check**: words go in `inst/WORDLIST` (see `.github/workflows/check-spelling.yaml`). Update the wordlist instead of disabling the check.
  That check reads only `DESCRIPTION`, `man/`, `vignettes/`, and the Markdown files at the root.
  `check-typos.yml` covers the pages: it flags known misspellings on the lines a pull request adds.
  A word that it misreads goes in `_typos.toml`.
- **PDF characters**: the PDF build stops at a character that its fonts lack, instead of leaving a blank.
  Quarto then names a `.log` file next to the page, whose "Missing character" line gives the character.
  Use math for a Greek letter or other symbol, or map the character in the `newunicodechar` block in `_quarto.yml`.
- **Link check**: tuned in `lychee.toml`; prefer fixing broken links over adding exceptions.
- **Other CI checks**: workflows also verify bibliography DOIs (`check-bibliography-dois.yml`) and flag non-standard characters (`check-non-standard-chars.yaml`). Fix the flagged source rather than relaxing the check.
- **Dependencies**: Dependabot auto-updates the `latex-macros` submodule and GitHub Actions (see `.github/dependabot.yml`); don't bump those by hand unless a PR needs it.

## Pull request expectations

- Keep PRs scoped --- bug fixes shouldn't smuggle in refactors.
- Write commit messages and PR descriptions explaining the *why*, not just the *what*.
- Don't bypass CI failures (spell check, link check, lint, bibliography DOIs, non-standard chars) --- fix the underlying issue.
- Don't commit `_site/` or `_freeze/` changes unless that is genuinely the intent of the PR.

## Shared lab rules

The lab's cross-repository rules live in [`Morrison-Lab/ai-config`](https://github.com/Morrison-Lab/ai-config),
which `.claude/settings.json` enables as the `ai-config@Morrison-Lab` plugin.
Enabling is not installing: a local session needs `claude plugin install ai-config@Morrison-Lab` once.
When the plugin is not loaded (for example, in a session rooted above this checkout),
read the rules from a clone of ai-config before content work, in particular:

- `shared/writing/` --- definitions, derivation steps, fact-checking, cross-references, plain prose
- `shared/coding/` --- R style, ASCII punctuation in source
- `skills/quarto-authoring/references/divs-and-spans.md` --- no theorem-type div nested inside another

## Things to avoid

- Reformatting unrelated files.
- Inventing URLs or citations --- only use sources actually present in `references.bib` or explicitly provided.

<!-- ai-config:begin (managed by Morrison-Lab/ai-config scripts/wire-repo-config.py) -->
## Cross-project agent rules (ai-config)

This repository follows the maintainer's cross-project agent rules in
[Morrison-Lab/ai-config](https://github.com/Morrison-Lab/ai-config).
If your harness has not already loaded them (Claude Code loads them through
the ai-config plugin), read
[AGENTS.md](https://github.com/Morrison-Lab/ai-config/blob/main/AGENTS.md)
before starting work, and follow it alongside this file.
This file's own instructions add to those rules, and win only where they are
more specific.

Also follow the [UCD-SERG Lab Manual](https://ucd-serg.github.io/lab-manual/)
(source: <https://github.com/UCD-SERG/lab-manual>) and, for prose,
[*Principles of Scientific Writing*](https://morrison-lab.github.io/psw/)
(source: <https://github.com/Morrison-Lab/psw>).
<!-- ai-config:end -->
