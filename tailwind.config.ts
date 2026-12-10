import type { Config } from 'tailwindcss';

const v = (name: string) => `rgb(var(--${name}) / <alpha-value>)`;

export default {
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        bg: v('bg'),
        surface: v('surface'),
        surface2: v('surface2'),
        line: v('line'),
        ink: v('ink'),
        muted: v('muted'),
        brand: v('brand'),
        accent: v('accent'),
        brute: v('brute'),
        better: v('better'),
        optimal: v('optimal'),
        solved: v('solved'),
        easy: v('easy'),
        medium: v('medium'),
        hard: v('hard'),
      },
      fontFamily: {
        sans: ['"Inter Variable"', 'Inter', 'ui-sans-serif', 'system-ui', 'sans-serif'],
        mono: ['"JetBrains Mono"', 'ui-monospace', 'SFMono-Regular', 'monospace'],
      },
      borderRadius: { '4xl': '2rem' },
      boxShadow: {
        soft: '0 1px 2px rgb(0 0 0 / 0.05), 0 10px 30px -12px rgb(0 0 0 / 0.25)',
        lift: '0 0 0 1px rgb(var(--brand) / 0.45), 0 18px 44px -14px rgb(var(--brand) / 0.45)',
        glow: '0 8px 28px -8px rgb(var(--brand) / 0.65)',
      },
      keyframes: {
        flash: { '0%': { backgroundColor: 'rgb(var(--brand) / 0.45)' }, '100%': { backgroundColor: 'rgb(var(--surface))' } },
      },
      animation: { flash: 'flash 0.9s ease-out' },
    },
  },
  plugins: [],
} satisfies Config;
