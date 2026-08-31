---
name: saas-redesign
description: Redesigns a Vue 3 application's UI into a modern SaaS-style interface — a left vertical navigation sidebar instead of a top nav bar, a consistent spacing and color token layer, and a polished professional look. Use this skill when asked to modernize, restyle, or redesign a Vue frontend, to convert a top nav to a sidebar, or to introduce a design system to a Vue app.
---

# SaaS redesign for Vue 3

Turns a functional-but-generic Vue 3 frontend into a modern SaaS interface: left
sidebar navigation, one design-token layer feeding every style, consistent spacing,
and a clean professional surface.

## When to use

Use for UI, layout, and visual work: converting a top nav to a sidebar, adding a
token system, tightening spacing, restyling cards/tables/badges, responsive polish.

Do **not** use for adding features, changing routes, backend/API work, or i18n
string changes. Those are out of scope even if they come up during the redesign.

## Hard rules

- **Delegate every `.vue` create or modify to the `vue-expert` subagent.** This is
  the mandatory rule in [CLAUDE.md](CLAUDE.md). Give vue-expert the specific file,
  the exact structural change, and the token names to use.
- **No emojis in the UI** (design system rule).
- Unique `v-for` keys — `sku`, `month`, `id`, never `index`.
- Do not touch `useFilters` / `useI18n` / `useAuth`, API calls in `api.js`, or any
  view's data logic. Styling and the surrounding shell markup only.
- Keep per-view styles in `<style scoped>`; keep global classes in `App.vue`.
- Do not convert Options API components to `<script setup>` (or vice versa).

## Process

Follow [assets/redesign-checklist.md](.claude/skills/saas-redesign/assets/redesign-checklist.md) top to bottom.

1. **Audit.** `grep -rnE '#[0-9a-fA-F]{3,6}' client/src` to see how bad the color
   duplication is. Map the nav structure, the global classes, and any repeated
   magic layout numbers (`max-width`, sticky `top:` offsets, bar heights).
2. **Install the token layer.** Copy
   [assets/design-tokens.css](.claude/skills/saas-redesign/assets/design-tokens.css)
   to `client/src/styles/tokens.css`, tune the values to the app's real palette
   (one canonical hex per role), `import './styles/tokens.css'` in
   `client/src/main.js`, and load the font (`<link>` in `index.html` or a system
   stack). Add `<meta name="viewport">` if missing.
3. **Restructure the shell.** In `App.vue`: `.app` becomes
   `display: grid; grid-template-columns: var(--sidebar-w) 1fr`. Move the nav links
   into `<aside class="sidebar">` as a vertical icon+label list (see
   [assets/AppSidebar.vue](.claude/skills/saas-redesign/assets/AppSidebar.vue) for
   the reference component). Active state via `active-class` / `exact-active-class`.
   Profile and language controls dock at the bottom of the sidebar. Wrap the
   secondary bar and `<main>` in a `.content` column.
4. **Fix the secondary bars.** A filter or search bar becomes `position: sticky;
   top: 0` at the top of `.content`. Remove the repeated `max-width` centering and
   express it once with `--content-max`.
5. **Restyle global classes** in `App.vue` to consume `var(--…)` tokens. Collapse
   duplicate color values to one token each (e.g. two blues become
   `--color-primary`). Cards, tables, badges, buttons, inputs, headers.
6. **Sweep scoped styles** view by view: literals become tokens; delete any locally
   re-declared copies of global classes now that the global ones are solid.
7. **Verify** with Playwright MCP against `http://localhost:3000`: every route,
   active-link highlight, a narrow viewport, and that existing interactions still
   work. Check `browser_console_messages` for errors.

## Design system spec

Token values live in `assets/design-tokens.css`. Summary:

| Group | Tokens | Notes |
|---|---|---|
| Surfaces | `--color-bg`, `--color-surface`, `--color-surface-2`, `--color-border`, `--color-border-strong` | one border color, one hover surface |
| Text | `--color-text`, `--color-text-muted`, `--color-text-subtle` | 3 levels, no more |
| Brand | `--color-primary`, `--color-primary-hover`, `--color-primary-soft` | one blue, not two |
| Status | `--color-{success,warning,danger,info}` + `-soft` | solid for text/borders, soft for backgrounds |
| Spacing | `--space-1`…`--space-8` | 4px base: 4, 8, 12, 16, 24, 32, 40, 48 |
| Radius | `--radius-sm` 6, `--radius-md` 10, `--radius-lg` 14, `--radius-full` | cards md, controls sm |
| Elevation | `--shadow-sm/md/lg` | sm resting card, lg modal |
| Type | `--font-sans`, `--text-xs`…`--text-2xl`, `--leading-*` | Inter + system fallback |
| Layout | `--sidebar-w` 240, `--sidebar-w-collapsed` 68, `--topbar-h` 56, `--content-max` | |

Rule: a component's `<style>` should contain almost no raw hex, rem, or px — it
references tokens. If a value is not covered by a token, add a token.

## Sidebar layout pattern

```css
.app {
  display: grid;
  grid-template-columns: var(--sidebar-w) 1fr;
  min-height: 100vh;
}
.sidebar { grid-row: 1 / -1; position: sticky; top: 0; height: 100vh; }
.content { display: flex; flex-direction: column; min-width: 0; }
```

- Active link: `<router-link active-class="active" exact-active-class="active">`.
- Content padding via `--space-5`; center wide content with `max-width: var(--content-max)`.
- Responsive: below ~900px collapse the sidebar to `--sidebar-w-collapsed` (icons
  only, hide `.brand-name` and `.nav-label`).

## This repo's specifics

- 6 routed views in [client/src/main.js](client/src/main.js): `/` Dashboard,
  `/inventory`, `/orders`, `/demand`, `/spending`, `/reports`.
- [client/src/App.vue](client/src/App.vue) holds the entire "design system" as an
  un-scoped `<style>` (global classes `.card`, `.stat-card`, `.badge`, `table`,
  `.page-header`, `.loading`, `.error`). No CSS variables exist yet. `'Inter'` is
  named in `body` but never loaded.
- [client/src/components/FilterBar.vue](client/src/components/FilterBar.vue) is a
  second sticky bar with `top: 70px` hard-coupled to the old 70px top nav — rework
  it to `top: 0` inside `.content`.
- Palette already in use: blue `#2563eb`, border `#e2e8f0`, bg `#f8fafc`, text
  `#0f172a`, muted `#64748b`. Duplicates to collapse: `#2563eb` vs `#3b82f6`; three
  greens; three oranges.
- `client/src/views/Backlog.vue` exists but is not routed — leave it alone.
- Start servers with the `start` skill; run tests with the `test` skill.
