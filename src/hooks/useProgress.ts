import { useSyncExternalStore } from 'react';
import { progressStore, type ProgressMap } from '../lib/progress';

export function useProgress(): ProgressMap {
  return useSyncExternalStore(progressStore.subscribe, progressStore.getSnapshot, progressStore.getSnapshot);
}
