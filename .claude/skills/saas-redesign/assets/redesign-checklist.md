# SaaS redesign checklist

Work top to bottom. Do not skip the audit.

## 1. Audit
- [ ] `grep -rnE '#[0-9a-fA-F]{3,6}' client/src` — count hardcoded colors, note duplicates
- [ ] List the current nav structure (file, element, how active state is set)
- [ ] List global style classes and where they live (usually `App.vue`)
- [ ] Note any magic layout numbers repeated across files (`max-width`, `top:`, heights)
- [ ] Confirm which components use `<script setup>` vs Options API (do not convert)

## 2. Token layer
- [ ] Copy `assets/design-tokens.css` to `client/src/styles/tokens.css`
- [ ] Tune token values to the app's existing palette (keep one canonical hex per role)
- [ ] `import './styles/tokens.css'` at the top of `client/src/main.js`
- [ ] Load the font: `<link>` in `index.html`, or `@font-face`, or a system stack
- [ ] Confirm `<meta name="viewport">` exists in `index.html`

## 3. App shell -> sidebar
- [ ] `.app` becomes `display: grid; grid-template-columns: var(--sidebar-w) 1fr`
- [ ] Move nav links into `<aside class="sidebar">` as a vertical list (icon + label)
- [ ] Active link via `active-class` / `exact-active-class`, not manual `$route` checks
- [ ] Profile / language / user controls dock at the bottom of the sidebar
- [ ] Wrap secondary bars + `<main>` in a `.content` column
- [ ] Secondary bar (filters/search) -> `position: sticky; top: 0` inside `.content`
- [ ] Drop repeated `max-width` centering; use `--content-max` in one place

## 4. Restyle globals
- [ ] Rewrite every global class to use `var(--...)` tokens
- [ ] Collapse duplicate color values (e.g. two blues -> `--color-primary`)
- [ ] Cards, tables, badges, buttons, inputs, headers all tokenized
- [ ] Consistent radius (cards `--radius-md`, controls `--radius-sm`)
- [ ] Consistent focus ring on interactive elements

## 5. Sweep scoped styles (per view / component)
- [ ] Replace literals with tokens
- [ ] Delete locally re-declared copies of global classes
- [ ] Keep all template logic, computed props, watchers, API calls untouched

## 6. Verify (definition of done)
- [ ] Every route renders with no console errors
- [ ] Sidebar shows, active item highlights correctly on each route
- [ ] Narrow viewport (~820px): sidebar collapses to an icon rail, no horizontal scroll
- [ ] Existing interactions still work (modals open, filters refetch, forms submit)
- [ ] `grep -nE '#[0-9a-fA-F]{6}' client/src/App.vue` returns only token definitions
- [ ] Backend / test suites unchanged and still green
