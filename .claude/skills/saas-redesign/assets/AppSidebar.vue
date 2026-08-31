<!--
  Reference sidebar shell for the saas-redesign skill.
  Copy into client/src/components/ and adapt: fill the `routes` array with the
  app's real routes, wire labels through the app's i18n (t('...')), and drop the
  app's profile / language controls into the #footer slot.

  Layout contract (defined by the parent App.vue):
    .app { display: grid; grid-template-columns: var(--sidebar-w) 1fr; }
  This component is the first grid column; the routed content is the second.
-->
<template>
  <aside class="sidebar" :class="{ collapsed }">
    <div class="brand">
      <span class="brand-mark">IM</span>
      <span v-if="!collapsed" class="brand-name">{{ title }}</span>
    </div>

    <nav class="nav">
      <router-link
        v-for="item in routes"
        :key="item.to"
        :to="item.to"
        class="nav-item"
        active-class="active"
        exact-active-class="active"
      >
        <span class="nav-icon" v-html="item.icon" />
        <span v-if="!collapsed" class="nav-label">{{ item.label }}</span>
      </router-link>
    </nav>

    <div class="sidebar-footer">
      <slot name="footer" />
    </div>
  </aside>
</template>

<script setup>
defineProps({
  title: { type: String, default: 'Inventory' },
  collapsed: { type: Boolean, default: false },
  // [{ to: '/inventory', label: 'Inventory', icon: '<svg .../>' }]
  routes: { type: Array, required: true }
})
</script>

<style scoped>
.sidebar {
  grid-row: 1 / -1;
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
  padding: var(--space-4) var(--space-3);
  background: var(--color-surface);
  border-right: 1px solid var(--color-border);
  height: 100vh;
  position: sticky;
  top: 0;
}

.brand {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  padding: var(--space-2) var(--space-2) var(--space-4);
}
.brand-mark {
  display: grid;
  place-items: center;
  width: 32px;
  height: 32px;
  border-radius: var(--radius-sm);
  background: var(--color-primary);
  color: #fff;
  font-weight: 700;
  font-size: var(--text-sm);
}
.brand-name {
  font-weight: 700;
  font-size: var(--text-md);
  color: var(--color-text);
}

.nav {
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
  flex: 1;
}
.nav-item {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  padding: var(--space-3);
  border-radius: var(--radius-sm);
  color: var(--color-text-muted);
  text-decoration: none;
  font-size: var(--text-base);
  font-weight: 500;
  transition: background 0.15s ease, color 0.15s ease;
}
.nav-item:hover {
  background: var(--color-surface-2);
  color: var(--color-text);
}
.nav-item.active {
  background: var(--color-primary-soft);
  color: var(--color-primary);
}
.nav-icon {
  display: grid;
  place-items: center;
  width: 20px;
  height: 20px;
  flex-shrink: 0;
}
.nav-icon :deep(svg) {
  width: 20px;
  height: 20px;
}

.sidebar-footer {
  border-top: 1px solid var(--color-border);
  padding-top: var(--space-3);
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
}

.sidebar.collapsed {
  --sidebar-w: var(--sidebar-w-collapsed);
}
.sidebar.collapsed .nav-item {
  justify-content: center;
}

@media (max-width: 900px) {
  .brand-name,
  .nav-label {
    display: none;
  }
}
</style>
