# h-t-analysis

Final project for the housing policy paper: a rich, scrolling narrative page (in the style of an Esri StoryMap) built with Vue 3 + Vite + Bun.

Linked from `housing-policy/projects/final-project`.

## Writing the story

The whole narrative lives in [`src/story.md`](src/story.md). Edit it with `bun dev` running and the page hot-reloads.

- Frontmatter (`kicker`, `title`, `subtitle`, `byline`, `cover`) fills the cover.
- `##` headings start numbered chapters; `>` blockquotes become pull quotes; captions are auto-numbered `Fig. 01…`.
- Standalone images render wider than the text; `<figure class="full">` spans the full screen.
- Annotated byte diagrams: `<figure class="bytes">` with `<span style="--w: 34" data-label="Housing">` fields (see the example in `story.md`).
- Put local images in `public/images/` and reference them as `/images/name.jpg`.
- Vue components (maps, charts) can be used inline once imported in a `<script setup>` block in the `.md` file.
- Styling: [`src/style.css`](src/style.css).

## Recommended IDE Setup

[VS Code](https://code.visualstudio.com/) + [Vue (Official)](https://marketplace.visualstudio.com/items?itemName=Vue.volar) (and disable Vetur).

## Recommended Browser Setup

- Chromium-based browsers (Chrome, Edge, Brave, etc.):
  - [Vue.js devtools](https://chromewebstore.google.com/detail/vuejs-devtools/nhdogjmejiglipccpnnnanhbledajbpd)
  - [Turn on Custom Object Formatter in Chrome DevTools](http://bit.ly/object-formatters)
- Firefox:
  - [Vue.js devtools](https://addons.mozilla.org/en-US/firefox/addon/vue-js-devtools/)
  - [Turn on Custom Object Formatter in Firefox DevTools](https://fxdx.dev/firefox-devtools-custom-object-formatters/)

## Type Support for `.vue` Imports in TS

TypeScript cannot handle type information for `.vue` imports by default, so we replace the `tsc` CLI with `vue-tsc` for type checking. In editors, we need [Volar](https://marketplace.visualstudio.com/items?itemName=Vue.volar) to make the TypeScript language service aware of `.vue` types.

## Customize configuration

See [Vite Configuration Reference](https://vite.dev/config/).

## Project Setup

```sh
bun install
```

### Compile and Hot-Reload for Development

```sh
bun dev
```

### Type-Check, Compile and Minify for Production

```sh
bun run build
```
