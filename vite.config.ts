/// <reference types="vitest/config" />
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import type { Plugin } from 'vite';

/** Preview bundle only: fonts come from Google Fonts instead of bundled files. */
function dropBundledFonts(): Plugin {
  return {
    name: 'drop-bundled-fonts',
    enforce: 'pre',
    resolveId(id) {
      return id.startsWith('@fontsource/') || id.startsWith('@fontsource-variable/') ? '\0empty-font.css' : null;
    },
    load(id) {
      return id === '\0empty-font.css' ? '' : null;
    },
  };
}

/**
 * Fills `__SITE_URL__` in index.html (the link-preview image needs a full URL).
 * Set SITE_URL at build time, e.g. https://you.github.io/repo; empty locally.
 */
function siteUrl(): Plugin {
  const url = (process.env.SITE_URL ?? '').replace(/\/$/, '');
  return { name: 'site-url', transformIndexHtml: (html) => html.replaceAll('__SITE_URL__', url) };
}

// `--mode preview-bundle` builds a self-contained copy with relative paths.
// BASE_PATH serves the site from a sub-folder, e.g. /repo/ on GitHub Pages.
export default defineConfig(({ mode }) => ({
  base: mode === 'preview-bundle' ? './' : process.env.BASE_PATH || '/',
  plugins: mode === 'preview-bundle' ? [dropBundledFonts(), siteUrl(), react()] : [siteUrl(), react()],
  worker: { format: 'es' },
  test: { include: ['tests/unit/**/*.test.ts'], environment: 'node' },
  build: {
    target: 'es2022',
    rollupOptions: {
      output: {
        manualChunks: {
          react: ['react', 'react-dom', 'react-router-dom'],
          motion: ['framer-motion'],
        },
      },
    },
  },
}));
