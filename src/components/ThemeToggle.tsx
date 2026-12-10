import { useTheme } from '../hooks/useTheme';
import { MoonIcon, SunIcon } from './Icons';

export function ThemeToggle() {
  const { isDark, cycle, choice } = useTheme();
  const label = `Switch to ${isDark ? 'light' : 'dark'} theme${choice === 'system' ? ' (currently following system)' : ''}`;
  return (
    <button type="button" onClick={cycle} className="icon-btn" aria-label={label} title={label}>
      {isDark ? <SunIcon /> : <MoonIcon />}
    </button>
  );
}
