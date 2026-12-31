# Style

The portfolio site, the Field notes reading path and this page share one visual
system: warm paper ground, near-black ink, one brick-red accent, one green for
good outcomes. `assets/style.css` is the stylesheet. There is no build step: a
page links the Google Fonts stylesheet and then `assets/style.css`.

## Tokens

| Token | Value | Use |
|---|---|---|
| `--paper` | `#e4e3dd` | page background |
| `--paper-2` | `#eceae4` | note and panel background |
| `--paper-3` | `#dcdad2` | inline code, progress track |
| `--ink` | `#15171a` | body text, headings, strong rules |
| `--muted` | `#5d5f5a` | captions, labels, secondary text |
| `--rule` | `#b6b5ad` | section rules, dividers |
| `--rule-soft` | `#cfcdc5` | table rows |
| `--accent` | `#b8321a` | kicker, section number, links on hover, one emphasis |
| `--ok` | `#1f5138` | positive result, seen marks, trap note border |
| `--code-bg` | `#17191d` | code block background |
| `--code-ink` | `#e6e4dd` | code text |

## Type and layout

- Archivo 400 / 500 / 600 / 700 for prose and headings.
- IBM Plex Mono 400 / 500 / 600 for kickers, labels, tables, code.
- Body 17px over 1.62; content column 760px; page 1180px; section gap 56px.
- h1 `clamp(34px, 5vw, 50px)` at -0.035em; h2 `clamp(25px, 3.4vw, 32px)`.
- Numbers sit in the mono face; table headers are mono, 9.5px, uppercase,
  letter-spaced 0.1em, with a 1px ink underline.

## Components

- Top bar: brand on the left, a mono sub on the right, 1px rule below.
- Kicker: mono 10.5px uppercase in the accent, above the title.
- Section head: accent `sec-num`, then h2.
- Stage card: 84px number column, h3, one-line description, paper line, build line.
- Notes: 3px left border; `note` rule colour, `why` accent, `trap` ok, `num` ink.
- Tables: `table-wrap`, no outer border, soft row rules, last row rule.
- Code: dark block, optional mono head and copy button, `.tok-*` classes.
- Check: `details.check`, accent summary, answer in 15px.
- Pills: mono 9.5px uppercase, 1px rule border; `red` and `green` variants.

## Rules

- No gradients, glows, rounded cards, emoji labels or illustrated icons. The
  only fills are the top progress bar, the small dot, and mono numbers.
- One accent per section: kicker, section number, or small mark. Links are ink
  with an underline that turns accent on hover.
- Borders are 1px; the accent band is 2px; the note border is 3px.
- Every page works at 360px and with `prefers-reduced-motion`. Focus outline is
  2px accent with 3px offset; print hides navigation and code buttons.
- A page is one self-contained HTML file plus the shared stylesheet. No
  framework, no build step, no client-side data fetching.

## Writing

- Start with the claim. No scene-setting.
- Use "is", "has" and plain verbs. One main point per sentence.
- A claim carries a number, a link, or a named source.
- Tables over paragraphs when comparing more than two things.
- Captions start with a bold noun phrase. Sentence case for headings.
- No exclamation marks, no "delve", no "leverage", no summary paragraph.

## Sources

- The portfolio site (the original tokens).
- The Field notes reading path that shares these tokens.
- `assets/style.css` in this repository (the copy).
