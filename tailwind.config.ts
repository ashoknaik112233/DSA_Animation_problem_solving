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
        brute: v('brute'),
        better: v('better'),
        optimal: v('optimal'),
        solved: v('solved'),
        easy: v('easy'),
        medium: v('medium'),
        hard: v('hard'),
      },
      fontFamily: {
        sans: ['"Space Grotesk"', 'ui-sans-serif', 'system-ui', 'sans-serif'],
        mono: ['"JetBrains Mono"', 'ui-monospace', 'SFMono-Regular', 'monospace'],
      },
      borderRadius: { '4xl': '2rem' },
      boxShadow: {
        soft: '0 1px 2px rgb(0 0 0 / 0.04), 0 8px 24px -8px rgb(0 0 0 / 0.12)',
        lift: '0 2px 4px rgb(0 0 0 / 0.06), 0 18px 40px -12px rgb(0 0 0 / 0.25)',
      },
      keyframes: {
        flash: { '0%': { backgroundColor: 'rgb(var(--brand) / 0.45)' }, '100%': { backgroundColor: 'rgb(var(--surface))' } },
      },
      animation: { flash: 'flash 0.9s ease-out' },
    },
  },
  plugins: [],
} satisfies Config;
