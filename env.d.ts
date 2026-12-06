/// <reference types="vite/client" />

declare module '*.md' {
  import type { DefineComponent } from 'vue'
  const component: DefineComponent
  export default component
  // frontmatter keys are exported individually
  export const kicker: string | undefined
  export const title: string | undefined
  export const subtitle: string | undefined
  export const byline: string | undefined
  export const cover: string | undefined
}
