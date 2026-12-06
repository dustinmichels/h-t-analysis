# Agent notes

## Story ↔ page sync

`story.md` (repo root) is the prose draft; `index.html` is the hand-written page. Nothing generates one from the other.

- After any change to either file, check the two still match in content (text, headings, images, captions, order).
- Usual direction: the user edits `story.md`, agent ports the changes into `index.html`, keeping the HTML's existing layout and interaction markup.
- If a change was made directly in `index.html` (wording, new images), copy it back into `story.md` so the draft stays the source of truth for prose.
