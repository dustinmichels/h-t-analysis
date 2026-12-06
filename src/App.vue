<script setup lang="ts">
import Story, * as meta from './story.md'
</script>

<template>
  <header class="cover grid">
    <p v-if="meta.kicker" class="kicker">{{ meta.kicker }}</p>
    <h1>{{ meta.title }}</h1>
    <p v-if="meta.subtitle" class="subtitle">{{ meta.subtitle }}</p>
    <p v-if="meta.byline" class="byline">{{ meta.byline }}</p>
    <img v-if="meta.cover" class="cover-image" :src="meta.cover" alt="" />
    <nav class="cover-links">
      <a href="https://housing-transportation-map.netlify.app/" target="_blank" rel="noopener">H+T Map ↗</a>
      <a href="./tools/">Tools for policy makers</a>
    </nav>
  </header>
  <main>
    <Story />
  </main>
</template>
