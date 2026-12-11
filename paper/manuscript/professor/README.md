# Graduation Thesis Source

This directory holds the single source of the submitted graduation thesis
(two research questions: coverage and generator sizing):

- `paper.md` is the Word route.
- `paper.tex` is the PDF route.

Edit both files together and keep them saying the same thing. The thesis
shares the analysis, evidence, tables, and figures with the journal manuscript
in `paper/manuscript/`; it is not an independent empirical pipeline.

Build the submission files with:

```bash
npm run thesis:build:assignment
```

The build stamps the title-page date, checks the text (AI-use declaration,
the fleet-composition numbers, Section 5.2, no first-entry material), copies
both files to `paper/submission/graduation-research-ii/`, and builds the Word
and PDF files there. It does not rewrite the text.

`npm run paper:build:professor` compiles the same LaTeX source to
`paper/share/professor-review-thesis.pdf` as a reading copy.

`npm run repo:check` excludes tables, captions, equations, and headings when
enforcing the APU minimum of 6,500 English main-text words.

Until December 2026 this directory held a longer professor-review version from
which the submitted thesis was generated. That version was last at commit
`bbef6a2`.

## Immutable Baseline Hashes

These hashes identify artifacts exactly as stored at tag
`professor-review-v1`. The source files in this directory use adjusted relative
figure paths and a thesis-format LaTeX wrapper, and the professor reading PDF is
a fresh compilation, so their working-tree byte hashes are not expected to
match the tagged files.

| Artifact at `professor-review-v1` | SHA-256 |
|:--|:--|
| `paper/manuscript/paper.md` | `d971a92f05961cc82288044298cf282c6359f50ee83c11f4a7fe0bd3ffe85209` |
| `paper/manuscript/paper.tex` | `418cba59463244c88368e7a0a156671ab096ad070286fe2848fdb64e92e5c39c` |
| `paper/share/waste-management-manuscript-latex.pdf` | `00b5ab260f097d5552f472a4fdff4dbb6b3b143cb853a0d3f733af5780dbbf99` |
| `paper/supplement/supplement.md` | `601d92c19804323c11a334c6fd0b20f4e511554fc25867f5d06a59504a72327e` |

The Git tag, rather than the mutable convenience PDF, is the authoritative
complete-repository baseline.
