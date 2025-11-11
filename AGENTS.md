# Agent Guidelines for Svelte v5 + Flowbite Svelte Project

## Project Overview

This is a **Svelte v5** project using **Flowbite Svelte** component library with **Tailwind CSS v4** and **Vite** as the build tool.

## Documentation References

- **Flowbite Svelte Components**: https://flowbite-svelte.com
- **Svelte v5 Documentation**: https://svelte.dev/docs/svelte/overview
- **Tailwind CSS v4**: https://tailwindcss.com/docs
- **Flowbite Svelte Icons**: https://flowbite-svelte.com/icons

## Svelte v5 Best Practices

### 1. Reactivity with Runes

Svelte 5 introduces **runes** - a new way to handle reactivity:

```svelte
<script lang="ts">
  // Use $state for reactive state
  let count = $state(0);
  
  // Use $derived for computed values
  let doubled = $derived(count * 2);
  
  // Use $effect for side effects
  $effect(() => {
    console.log(`Count is now ${count}`);
  });
  
  // Use $props for component props
  let { title, items = [] } = $props<{ title: string; items?: string[] }>();
</script>
```

**Key Points:**
- Replace `let` declarations with `$state()` for reactive variables
- Replace `$:` reactive statements with `$derived()` for computed values
- Replace `$:` blocks with `$effect()` for side effects
- Use `$props()` instead of `export let` for component props
- Use `$bindable()` for two-way binding props

### 2. Component Props Pattern

```svelte
<script lang="ts">
  interface Props {
    title: string;
    subtitle?: string;
    count?: number;
    onUpdate?: (value: number) => void;
  }
  
  let { 
    title, 
    subtitle = 'Default subtitle', 
    count = 0,
    onUpdate 
  } = $props<Props>();
</script>
```

### 3. Event Handling

Svelte 5 uses standard DOM event handlers:

```svelte
<script lang="ts">
  let count = $state(0);
  
  function handleClick() {
    count++;
  }
</script>

<button onclick={handleClick}>
  Clicked {count} times
</button>
```

**No more `on:click`** - use lowercase `onclick`, `onchange`, etc.

### 4. Snippets (Replacing Slots)

Svelte 5 introduces **snippets** as a more powerful alternative to slots:

```svelte
<script lang="ts">
  let { children, header } = $props<{ 
    children: Snippet; 
    header?: Snippet<[string]> 
  }>();
</script>

{#if header}
  {@render header('Header Text')}
{/if}

<div class="content">
  {@render children()}
</div>
```

Usage:
```svelte
<MyComponent>
  {#snippet header(text)}
    <h1>{text}</h1>
  {/snippet}
  
  <p>Main content</p>
</MyComponent>
```

### 5. Bind Directive Updates

```svelte
<script lang="ts">
  let value = $state('');
</script>

<!-- Still use bind: for form inputs -->
<input bind:value />
```

## Flowbite Svelte Best Practices

### 1. Importing Components

Always import from the main package:

```svelte
<script lang="ts">
  import { Button, Card, Modal, Dropdown } from 'flowbite-svelte';
  import { ChevronDownOutline } from 'flowbite-svelte-icons';
</script>
```

### 2. Common Flowbite Components

**Buttons:**
```svelte
<Button color="primary">Primary Button</Button>
<Button color="alternative">Secondary Button</Button>
<Button outline>Outline Button</Button>
<Button size="xs">Small Button</Button>
```

**Cards:**
```svelte
<Card>
  <h5 class="mb-2 text-2xl font-bold tracking-tight text-gray-900 dark:text-white">
    Card Title
  </h5>
  <p class="font-normal text-gray-700 dark:text-gray-400">
    Card content
  </p>
</Card>
```

**Modals:**
```svelte
<script lang="ts">
  let modalOpen = $state(false);
</script>

<Button onclick={() => modalOpen = true}>Open Modal</Button>

<Modal title="My Modal" bind:open={modalOpen}>
  <p>Modal content here</p>
</Modal>
```

**Forms:**
```svelte
<script lang="ts">
  import { Label, Input, Checkbox, Select } from 'flowbite-svelte';
  
  let email = $state('');
  let password = $state('');
  let remember = $state(false);
</script>

<Label>
  Email
  <Input type="email" bind:value={email} placeholder="name@company.com" />
</Label>

<Label>
  Password
  <Input type="password" bind:value={password} />
</Label>

<Checkbox bind:checked={remember}>Remember me</Checkbox>
```

**Dropdowns:**
```svelte
<script lang="ts">
  import { Button, Dropdown, DropdownItem } from 'flowbite-svelte';
  import { ChevronDownOutline } from 'flowbite-svelte-icons';
</script>

<Button>
  Dropdown
  <ChevronDownOutline class="w-3 h-3 ms-2" />
</Button>
<Dropdown>
  <DropdownItem>Dashboard</DropdownItem>
  <DropdownItem>Settings</DropdownItem>
  <DropdownItem>Sign out</DropdownItem>
</Dropdown>
```

### 3. Dark Mode Support

This project uses Tailwind's dark mode with custom variant. Use dark: prefix for dark mode styles:

```svelte
<div class="bg-white dark:bg-gray-800 text-gray-900 dark:text-white">
  Content that adapts to dark mode
</div>
```

Toggle dark mode by adding/removing `dark` class on root element:

```svelte
<script lang="ts">
  function toggleDarkMode() {
    document.documentElement.classList.toggle('dark');
  }
</script>
```

### 4. Icons

Use Flowbite Svelte Icons:

```svelte
<script lang="ts">
  import { 
    UserOutline, 
    HomeOutline, 
    CogOutline 
  } from 'flowbite-svelte-icons';
</script>

<UserOutline class="w-5 h-5" />
<HomeOutline class="w-6 h-6 text-blue-500" />
```

## Styling Guidelines

### 1. Tailwind CSS v4

This project uses **Tailwind CSS v4** with custom theme configuration in `src/app.css`:

```css
@theme {
  --color-primary-500: #fe795d;
  --color-secondary-500: #0ea5e9;
}
```

Use these custom colors:
```svelte
<div class="bg-primary-500 text-white">Primary colored section</div>
<Button color="primary">Uses primary color</Button>
```

### 2. Component Styling

- Prefer Tailwind utility classes over custom CSS
- Use Flowbite's built-in props (color, size, etc.) when available
- Keep custom styles in component `<style>` blocks when necessary
- Use `:global()` for global styles sparingly

```svelte
<style>
  .custom-container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 1rem;
  }
</style>
```

### 3. Responsive Design

Use Tailwind's responsive prefixes:

```svelte
<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
  <!-- Content -->
</div>
```

## File Organization

```
src/
├── lib/
│   ├── components/     # Reusable components
│   ├── stores/         # Svelte stores (if needed)
│   ├── utils/          # Utility functions
│   └── types/          # TypeScript types
├── routes/             # Pages/routes
├── app.css             # Global styles and Tailwind config
└── App.svelte          # Main app component
```

## TypeScript Usage

Always use TypeScript for type safety:

```svelte
<script lang="ts">
  import type { ComponentProps } from 'svelte';
  import { Button } from 'flowbite-svelte';
  
  interface User {
    id: number;
    name: string;
    email: string;
  }
  
  let users = $state<User[]>([]);
  
  type ButtonProps = ComponentProps<Button>;
</script>
```

## Common Patterns

### 1. Form Handling

```svelte
<script lang="ts">
  import { Label, Input, Button, Helper } from 'flowbite-svelte';
  
  let formData = $state({
    name: '',
    email: '',
    password: ''
  });
  
  let errors = $state<Record<string, string>>({});
  
  function handleSubmit(e: SubmitEvent) {
    e.preventDefault();
    // Validation logic
    if (!formData.email.includes('@')) {
      errors.email = 'Invalid email';
      return;
    }
    // Submit logic
  }
</script>

<form onsubmit={handleSubmit}>
  <Label>
    Name
    <Input bind:value={formData.name} />
    {#if errors.name}
      <Helper color="red">{errors.name}</Helper>
    {/if}
  </Label>
  
  <Button type="submit">Submit</Button>
</form>
```

### 2. Loading States

```svelte
<script lang="ts">
  import { Button, Spinner } from 'flowbite-svelte';
  
  let loading = $state(false);
  
  async function fetchData() {
    loading = true;
    try {
      // Fetch logic
    } finally {
      loading = false;
    }
  }
</script>

{#if loading}
  <Spinner />
{:else}
  <Button onclick={fetchData}>Load Data</Button>
{/if}
```

### 3. Lists with Transitions

```svelte
<script lang="ts">
  import { fade, slide } from 'svelte/transition';
  
  let items = $state(['Item 1', 'Item 2', 'Item 3']);
</script>

{#each items as item (item)}
  <div transition:slide>
    {item}
  </div>
{/each}
```

## Performance Tips

1. **Use `$derived` efficiently**: Only derive values that actually need to be computed
2. **Avoid unnecessary reactivity**: Don't use `$state()` for values that don't change
3. **Lazy load components**: Use dynamic imports for large components
4. **Optimize images**: Use appropriate formats and sizes
5. **Minimize bundle size**: Import only needed Flowbite components

## Testing Considerations

- Use `@testing-library/svelte` for component testing
- Test user interactions, not implementation details
- Mock Flowbite components when needed
- Use TypeScript for better test type safety

## Common Gotchas

1. **Svelte 5 Migration**: If updating from Svelte 4, remember:
   - `export let` → `$props()`
   - `$:` reactive declarations → `$derived()` or `$effect()`
   - `on:event` → `onevent`
   - Slots → Snippets (in most cases)

2. **Flowbite + Tailwind**: Flowbite components already include Tailwind classes - avoid class conflicts

3. **Dark Mode**: Ensure all custom components support dark mode with `dark:` variants

4. **Form Binding**: Use `bind:value` for inputs, `bind:checked` for checkboxes, `bind:group` for radio groups

## Additional Resources

- Flowbite Svelte Playground: https://flowbite-svelte.com/docs/pages/playground
- Svelte 5 Migration Guide: https://svelte.dev/docs/svelte/v5-migration-guide
- Tailwind CSS v4 Documentation: https://tailwindcss.com/blog/tailwindcss-v4-beta

## Code Review Checklist

Before committing code, ensure:
- ✅ TypeScript types are properly defined
- ✅ Components use Svelte 5 runes (`$state`, `$derived`, `$props`)
- ✅ Flowbite components are used where appropriate
- ✅ Dark mode is supported with `dark:` classes
- ✅ Responsive design is implemented
- ✅ No console errors or warnings
- ✅ Accessibility attributes (ARIA) are included where needed
- ✅ Code follows project conventions and style
