# Decisions

One short file per style decision, so the reason survives after the value changes.

Name: `NNNN-short-title.md`, numbered in order. Never renumber; if a decision is
reversed, write a new one that supersedes it.

Status:
- `accepted`: the user decided it.
- `proposed`: written in by Claude to fill a gap. It's in use, but not yet confirmed by the
  user. Confirm it, or supersede it.
- `superseded by NNNN`.

| # | Decision | Status |
|---|---|---|
| 0001 | CSS custom properties as tokens | proposed |
| 0002 | ModernAfrica direction | accepted |
| 0003 | Light default, dark variant | accepted |
| 0004 | System typefaces, no webfonts | superseded by 0009 |
| 0005 | Colour roles: terracotta, indigo, ochre, acacia | superseded by 0008 |
| 0006 | Geometric pattern bands | superseded by 0009 |
| 0007 | Flat opaque surfaces | superseded by 0009 |
| 0008 | Black and white | accepted |
| 0009 | Serif display, square shapes, thin monochrome bands | accepted |
| 0010 | Map overlays keep their colours | accepted |

## Template

```markdown
# NNNN. Title

Date: YYYY-MM-DD
Status: accepted | proposed | superseded by NNNN

## Decision
What was decided, in one or two sentences.

## Why
The reason, including what was rejected.

## Affects
Tokens and docs that changed.
```
