# Project Instructions — Manuel Immobilier HTML

## What this project is
Conversion of a French real estate manual (Markdown) into a pedagogical, visual, print-ready HTML document (A4 format). One Markdown source, one HTML output. No framework, no build step, no dependencies.

## Files
- `manuel-immobilier.md` — source of truth. READ ONLY. Never modify.
- `real-estate-fundamentals.html` — the output. Only file to edit.
- `AGENT_BRIEF.md` — full technical documentation. Read this first, every time.
- `DEVIN_PROMPT.md` — current mission brief.

## Before doing anything
Read `AGENT_BRIEF.md` entirely. It contains the CSS component library, footnote system, page numbering, current progress, and all conventions. Do not guess — it is all documented there.

## Content rules
- Never skip a subsection from the Markdown. Every `X.X.X` point must appear in the HTML.
- Never invent content not present in the Markdown source.
- Never renumber chapters.
- Every statistic or precise figure must have a sourced footnote. If a figure cannot be sourced with certainty, rephrase without the number.
- Preferred sources: OFS, OFL, BNS/SNB, IAZI, Wüest Partner, Swiss federal law (CC, CO), CBRE, JLL.

## Style rules
- All text must be justified (already set globally in CSS — do not override).
- No word hyphenation (already set globally — `hyphens: none`).
- Narrative, pedagogical tone. No dry bullet lists inside content paragraphs.
- Swiss examples first (Zurich, Geneva, Lausanne, Basel, Bern). International examples as complement.
- Always add a transition between sections and between chapters.
- End every major section with a `.card card-key` synthesis card.

## HTML structure rules
- Only add content before `</body></html>` at the end of the file.
- Do not modify the `<style>` block.
- Do not modify any existing page content.
- Use only CSS classes already defined in the `<style>` block. No new classes.
- Each page = `<div class="page">` with a `page-header`, content, and `page-footer`.

## Footnote rules
- Footnotes are numbered continuously across the entire document (no reset per chapter).
- Current last footnote: check `AGENT_BRIEF.md` section 9 for the up-to-date number.
- Format in text: `<sup class="ref"><a href="#fnX-Y" id="refX-Y">N</a></sup>`
- Format in footer: `<p id="fnX-Y"><sup>N</sup> Author (Year). <em>Title</em>. Publisher. Detail.</p>`

## Testing before finishing
- Open the HTML file in a browser and visually check each new page.
- Confirm no page overflows its A4 boundaries visually.
- Confirm all footnote anchors (#fnX-Y) resolve correctly.
- Confirm no Markdown subsection was omitted (Ctrl+F check).
- Confirm no bare statistic without a footnote reference.
- Confirm page numbers are sequential with no gaps or duplicates.

## After finishing
- Update `AGENT_BRIEF.md`: progress table, last footnote number used, next task.
- Commit message format: `feat: [Chapter X] [Section range] (pages N–M)`
- Open a PR. Do not merge autonomously.

## Permissions logic
Allow without asking:
- Read any file in this workspace
- Edit `real-estate-fundamentals.html`
- Edit `AGENT_BRIEF.md` (progress updates only)
- Open HTML in browser for visual check

Ask before doing:
- Editing any other file
- Creating new files not listed above
- Any external HTTP request

Never do:
- Modify `manuel-immobilier.md`
- Delete any file
- Push directly to main
- Invent statistics without sources
