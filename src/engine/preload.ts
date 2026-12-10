/**
 * Start downloading the Python runtime while the learner is still browsing
 * (home or topic page), so their first problem opens without a wait.
 *
 * Skipped when the browser asks to save data or reports a slow connection:
 * the runtime is about 11 MB and some visitors never open a problem.
 */
import { getEngine } from './client';

interface NetworkInfo {
  saveData?: boolean;
  effectiveType?: string;
}

let scheduled = false;

export function preloadPython(delayMs = 2500) {
  if (scheduled || typeof window === 'undefined') return;
  const net = (navigator as Navigator & { connection?: NetworkInfo }).connection;
  if (net?.saveData || (net?.effectiveType && /(^|-)2g|3g/.test(net.effectiveType))) return;
  scheduled = true;
  const start = () => {
    getEngine()
      .init()
      .catch(() => {
        // The problem page retries and shows the error; nothing to do here.
      });
  };
  // Wait until the page has settled so the download never competes with it.
  window.setTimeout(() => {
    if ('requestIdleCallback' in window) window.requestIdleCallback(start, { timeout: 4000 });
    else start();
  }, delayMs);
}
