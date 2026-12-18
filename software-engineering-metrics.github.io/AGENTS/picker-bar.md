# PickerBar (theme, locale, text size, share, search)

Part of [AGENTS.md](../AGENTS.md).

The header's four icon buttons are `@lilydesignsystem/svelte-picker-bar`
(wired up in `+layout.svelte`), which composes four Lily helpers:

- **Theme**: `themesUrl="/assets/themes/"`. `themes` is left undefined in the
  browser, so the picker lists `svelte-picker-bar`'s own `DEFAULT_THEMES`
  (67 themes, including "NHS Wales DHCW Light" and "NHS Wales DHCW Dark") with
  its own labels. It is `[]` while prerendering, to keep the option list out of
  every page. The theme files, `static/assets/themes/*.css`, are synced
  verbatim from the pinned `@lilydesignsystem/themes` package by
  `pnpm run themes` (`scripts/sync-themes.mjs`) — never hand-edited. Upgrade
  both packages together: every slug in `DEFAULT_THEMES` needs a file there.
  Each is Lily's real theme: its raw `--color-*` palette, Lily's own derived
  `--lily-*` bridge tokens (`--lily-surface`, `--lily-text`, `--lily-link`,
  `--lily-border`, `--lily-shadow-sm/lg`, `--lily-radius-md/lg`,
  `--lily-font-body`, `--lily-font-mono`, ...), and the full Lily class-hook
  stylesheet. Use `--lily-link` for coloured text: `--color-primary` is a fill,
  and is too faint as text in some themes.
  `static/assets/style.css` reads those tokens via `var(...)`; it computes a
  few more Lily doesn't define by name (`--lily-primary-hover`,
  `--lily-text-subtle`, `--lily-tint`) from the same `--color-*` primitives,
  so they still switch per theme. Since every Lily component rule is
  zero-specificity (`:where(...)`/`@layer`), this site's own rules for any
  hook it also targets (`.card`, `.hero`, ...) still win the cascade
  unmodified — see `static/assets/style.css`'s own header comment for the
  full account. Persisted to `localStorage['lily-theme']`, with
  `detectFromSystem` for a first-visit OS-preference match. See
  `src/app.html` for the before-first-paint bootstrap script that reads the
  stored theme (and text size), and loads that theme's stylesheet when it is
  not light or dark, so a returning visitor never sees a flash of the wrong one.
- **Locale**: `locales={LOCALE_CODES}`, `localeLabels={LOCALE_LABELS}`. Unlike
  Lily's own default behaviour (set `lang`/`dir` on `<html>` and stop), this
  site's locales are separate prerendered routes, so `+layout.svelte`'s
  `onLocaleChange` calls `goto()` on top of that; `value={currentLocale}`
  keeps the picker's own display in sync with the URL on every navigation,
  not only ones made through the picker itself.
- **Text size**: Lily's default seven-slug scale (`largest` … `smallest`),
  applied as a `font-size` percentage on `:root[data-text-size="…"]` in
  `style.css`, so every `rem`-based size in the file scales with it.
  Persisted to `localStorage['lily-text-size']`.
- **Share**: two destinations (email, Mastodon) plus the built-in copy-link
  item. `shareProps.url` is built from `page.url.pathname` against this
  site's real deployed origin rather than passed as `page.url.href` directly,
  because SvelteKit's prerender crawler runs every page through a placeholder
  origin (`http://sveltekit-prerender/`) that would otherwise leak into a
  statically-rendered share link.

**Versions.** `svelte-headless` is a peer dependency of the picker bar, so
`package.json` lists it directly. The `overrides` that once forced fixed picker
versions are gone: `svelte-picker-bar` 0.12.0 declares correct ranges itself.
`pnpm-workspace.yaml` exempts exact, newly published Lily versions from pnpm's
minimum release age; add one only with the maintainer's approval.
