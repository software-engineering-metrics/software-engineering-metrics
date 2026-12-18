#!/usr/bin/env node
// Copies every full theme stylesheet from the pinned
// @lilydesignsystem/themes package into static/assets/themes/, so
// ThemePicker's themesUrl can serve them as plain static files (it fetches
// them at runtime via a <link>, so they must be on disk under static/, not
// just importable from node_modules). The copied files are committed — this
// script exists to regenerate them after a version bump. Never hand-edit
// files under static/assets/themes/; bump the dependency in package.json
// and re-run `pnpm run themes` instead.
import { existsSync, copyFileSync, mkdirSync, readdirSync, rmSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, '..');
const packageDist = path.resolve(root, 'node_modules/@lilydesignsystem/themes/dist');
const targetThemes = path.resolve(root, 'static/assets/themes');

if (!existsSync(packageDist)) {
  console.error(`@lilydesignsystem/themes is not installed: ${packageDist} not found.`);
  console.error('Run `pnpm install` first.');
  process.exit(1);
}

// Only the full sheets (dist/<theme>.css), not the per-entry cuts in
// dist/<theme>/. The picker lists svelte-picker-bar's own DEFAULT_THEMES, so
// every slug there must have a file here.
const cssFiles = (dir) => readdirSync(dir).filter((name) => name.endsWith('.css'));
const themes = cssFiles(packageDist);

mkdirSync(targetThemes, { recursive: true });
for (const name of cssFiles(targetThemes)) {
  if (!themes.includes(name)) rmSync(path.join(targetThemes, name));
}
for (const name of themes) {
  copyFileSync(path.join(packageDist, name), path.join(targetThemes, name));
}
console.log(`Synced ${themes.length} themes to static/assets/themes/ from @lilydesignsystem/themes`);
