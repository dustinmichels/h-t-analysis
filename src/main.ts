import './style.css'

// Reveal the page (see loading styles in index.html) once fonts are in, so text doesn't reflow.
document.fonts.ready.then(() => document.documentElement.classList.add('loaded'))
