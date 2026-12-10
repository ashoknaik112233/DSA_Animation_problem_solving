import { useRef, useState } from 'react';
import { downloadBackup, parseBackup, restoreBackup } from '../lib/backup';

/** "Back up" and "Restore" for the progress kept in this browser. */
export function BackupButtons() {
  const input = useRef<HTMLInputElement>(null);
  const [message, setMessage] = useState<{ ok: boolean; text: string } | null>(null);

  const onFile = async (file: File | undefined) => {
    if (!file) return;
    const { data, error } = parseBackup(await file.text());
    if (input.current) input.current.value = '';
    if (error || !data) {
      setMessage({ ok: false, text: error ?? 'Could not read this file.' });
      return;
    }
    if (!window.confirm('Restoring replaces the progress and code saved in this browser with the backup. Continue?')) return;
    try {
      const n = restoreBackup(data);
      setMessage({ ok: true, text: `Restored ${n} saved item${n === 1 ? '' : 's'}.` });
    } catch {
      setMessage({ ok: false, text: 'This browser would not let us save the backup (storage may be full or blocked).' });
    }
  };

  const btn = 'rounded-lg border border-line px-2.5 py-1 text-xs font-medium text-muted transition-colors hover:bg-surface2 hover:text-ink';
  return (
    <div>
      <div className="flex flex-wrap items-center gap-2">
        <button type="button" className={btn} onClick={() => downloadBackup()}>
          Back up progress
        </button>
        <button type="button" className={btn} onClick={() => input.current?.click()}>
          Restore
        </button>
        <input ref={input} type="file" accept="application/json,.json" className="hidden" onChange={(e) => void onFile(e.target.files?.[0])} aria-label="Choose a backup file" />
      </div>
      {message && (
        <p className={`mt-2 text-xs ${message.ok ? 'text-solved' : 'text-hard'}`} role="status">
          {message.text}
        </p>
      )}
    </div>
  );
}
