import { MotionConfig } from 'framer-motion';
import { useCallback, useEffect, useMemo, useState } from 'react';
import { Link, NavLink, Outlet, useLocation } from 'react-router-dom';
import { SearchIcon } from './Icons';
import { FEEDBACK_URL, REPO_URL } from '../lib/site';
import { Logo } from './Logo';
import { SearchContext } from './searchContext';
import { SearchPalette } from './SearchPalette';
import { ThemeToggle } from './ThemeToggle';

const navCls = ({ isActive }: { isActive: boolean }) =>
  `inline-flex min-h-[44px] items-center rounded-xl px-3 text-sm font-medium transition-colors ${
    isActive ? 'bg-surface2 text-ink' : 'text-muted hover:text-ink'
  }`;

export function Layout() {
  const [searchOpen, setSearchOpen] = useState(false);
  const location = useLocation();
  const open = useCallback(() => setSearchOpen(true), []);
  const ctx = useMemo(() => ({ open }), [open]);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        setSearchOpen((o) => !o);
      } else if (e.key === '/' && !searchOpen) {
        const t = e.target as HTMLElement | null;
        if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.isContentEditable)) return;
        e.preventDefault();
        setSearchOpen(true);
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [searchOpen]);

  useEffect(() => {
    if (!location.hash) window.scrollTo({ top: 0 });
  }, [location.pathname, location.hash]);

  const isProblem = location.pathname.startsWith('/problem/');

  return (
    <MotionConfig reducedMotion="user">
      <SearchContext.Provider value={ctx}>
        <a href="#main" className="sr-only focus:not-sr-only focus:fixed focus:left-3 focus:top-3 focus:z-50 focus:rounded-xl focus:bg-surface focus:px-4 focus:py-3">
          Skip to content
        </a>
        <header className="sticky top-0 z-40 border-b border-line/70 bg-bg/80 backdrop-blur-md">
          <div className={`flex h-16 items-center gap-2 ${isProblem ? 'shell-full' : 'shell'}`}>
            <Logo />
            <nav className="ml-2 hidden items-center gap-1 sm:flex" aria-label="Main">
              <NavLink to="/" end className={navCls}>Roadmap</NavLink>
              <NavLink to="/problems" className={navCls}>Problems</NavLink>
              <NavLink to="/about" className={navCls}>About</NavLink>
            </nav>
            <div className="ml-auto flex items-center gap-2">
              <NavLink to="/problems" className={(s) => `${navCls(s)} sm:hidden`}>Problems</NavLink>
              <button
                type="button"
                onClick={open}
                className="inline-flex h-11 items-center gap-2 rounded-2xl border border-line bg-surface px-3 text-sm text-muted transition-colors hover:bg-surface2 md:min-w-[220px]"
                aria-label="Search (Ctrl K)"
              >
                <SearchIcon size={18} />
                <span className="hidden md:inline">Search problems…</span>
                <kbd className="ml-auto hidden rounded-md border border-line px-1.5 font-mono text-[11px] md:inline">Ctrl K</kbd>
              </button>
              <ThemeToggle />
            </div>
          </div>
        </header>
        <main id="main" className="min-h-[calc(100vh-4rem)]">
          <Outlet />
        </main>
        <footer className="border-t border-line/70">
          <div className="shell flex flex-col gap-3 py-8 text-sm text-muted sm:flex-row sm:items-center sm:justify-between">
            <p>Not affiliated with LeetCode. Problems are classic algorithm challenges, explained in our own words.</p>
            <div className="flex flex-wrap gap-x-4 gap-y-2">
              <Link to="/about" className="hover:text-ink">About</Link>
              <Link to="/problems" className="hover:text-ink">All problems</Link>
              <a href={FEEDBACK_URL} target="_blank" rel="noreferrer noopener" className="hover:text-ink">Report an issue</a>
              <a href={REPO_URL} target="_blank" rel="noreferrer noopener" className="hover:text-ink">Source (MIT)</a>
            </div>
          </div>
        </footer>
        <SearchPalette open={searchOpen} onClose={() => setSearchOpen(false)} />
      </SearchContext.Provider>
    </MotionConfig>
  );
}
