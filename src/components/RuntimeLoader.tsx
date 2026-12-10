import type { LoadProgress } from '../engine/types';

export function RuntimeLoader({ progress, onRetry }: { progress: LoadProgress; onRetry?: () => void }) {
  if (progress.phase === 'error') {
    return (
      <div className="rounded-2xl border border-hard/40 bg-hard/10 p-4 text-sm" role="alert">
        <p className="font-semibold text-hard">Could not start the Python runtime.</p>
        <p className="mt-1 text-muted">{progress.message}. Check your connection and try again – the written answer above still works offline.</p>
        {onRetry && (
          <button type="button" onClick={onRetry} className="btn-ghost mt-3">
            Try again
          </button>
        )}
      </div>
    );
  }
  const pct =
    progress.phase === 'download' ? Math.round((progress.loaded / Math.max(1, progress.total)) * 90) : progress.phase === 'ready' ? 100 : 95;
  const mb = (n: number) => (n / 1_000_000).toFixed(1);
  return (
    <div className="rounded-2xl border border-line bg-surface p-4" role="status" aria-live="polite">
      <div className="mb-2 flex items-center justify-between text-sm">
        <span className="font-medium">{progress.phase === 'download' ? 'Downloading the Python runtime' : progress.message}</span>
        <span className="font-mono text-xs text-muted">{pct}%</span>
      </div>
      <div className="h-2 overflow-hidden rounded-full bg-surface2" role="progressbar" aria-valuenow={pct} aria-valuemin={0} aria-valuemax={100} aria-label="Loading Python">
        <div className="h-full rounded-full bg-gradient-to-r from-brute via-better to-optimal transition-[width] duration-300" style={{ width: `${pct}%` }} />
      </div>
      <p className="mt-2 text-xs text-muted">
        {progress.phase === 'download'
          ? `${mb(progress.loaded)} of ~${mb(progress.total)} MB · only the first time, then it is cached`
          : 'Almost there…'}
      </p>
    </div>
  );
}
