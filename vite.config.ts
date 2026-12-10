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

// `--mode preview-bundle` builds a self-contained copy with relative paths.
export default defineConfig(({ mode }) => ({
  base: mode === 'preview-bundle' ? './' : '/',
  plugins: mode === 'preview-bundle' ? [dropBundledFonts(), react()] : [react()],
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
